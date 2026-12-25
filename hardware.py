"""Read-only inventory and an opt-in portrait encode benchmark."""
import csv
import ctypes
import json
import os
from pathlib import Path
import platform
import shutil
import statistics
import subprocess
import tempfile
import time

MIB = 1024 ** 2
FRAMES = 90
SIZE = (1080, 1920)


def memory():
    if os.name == "nt":
        class Status(ctypes.Structure):
            _fields_ = [("length", ctypes.c_uint32), ("load", ctypes.c_uint32),
                        ("total", ctypes.c_uint64), ("available", ctypes.c_uint64),
                        ("other", ctypes.c_uint64 * 5)]
        data = Status()
        data.length = ctypes.sizeof(data)
        if ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(data)):
            return data.total // MIB, data.available // MIB
    elif Path("/proc/meminfo").is_file():
        fields = {}
        for line in Path("/proc/meminfo").read_text().splitlines():
            if line.startswith(("MemTotal:", "MemAvailable:")):
                fields[line.split(":")[0]] = int(line.split()[1]) // 1024
        return fields.get("MemTotal"), fields.get("MemAvailable")
    elif hasattr(os, "sysconf") and "SC_PHYS_PAGES" in os.sysconf_names:
        return os.sysconf("SC_PHYS_PAGES") * os.sysconf("SC_PAGE_SIZE") // MIB, None
    return None, None


def cpu():
    if os.name == "nt":
        import winreg
        with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE,
                            r"HARDWARE\DESCRIPTION\System\CentralProcessor\0") as key:
            return winreg.QueryValueEx(key, "ProcessorNameString")[0].strip()
    return platform.processor() or None


def displays():
    if os.name != "nt":
        return []
    class Display(ctypes.Structure):
        _fields_ = [("size", ctypes.c_uint32), ("device", ctypes.c_wchar * 32),
                    ("label", ctypes.c_wchar * 128), ("flags", ctypes.c_uint32),
                    ("unused", ctypes.c_wchar * 256)]
    adapter = Display()
    adapter.size = ctypes.sizeof(adapter)
    names = []
    for i in range(64):
        if not ctypes.windll.user32.EnumDisplayDevicesW(None, i, ctypes.byref(adapter), 0):
            break
        if adapter.label and adapter.label not in names:
            names.append(adapter.label)
    return names


def parse_gpu(text):
    devices = []
    for row in csv.reader(text.splitlines(), skipinitialspace=True):
        if len(row) != 3 or not row[0].strip():
            continue
        total, free = (int(v.strip()) if v.strip().isdecimal() else None for v in row[1:])
        if total is not None and free is not None and free > total:
            free = None
        devices.append(dict(name=row[0].strip(), total_mib=total, free_mib=free))
    return devices


def inventory():
    result = dict(cpu_threads=os.cpu_count(), cpu=None, ram_mib=None,
                  available_mib=None, displays=[], nvidia=[], warnings=[])
    for label, probe in (("cpu", cpu), ("ram", memory), ("displays", displays)):
        try:
            value = probe()
            if label == "ram":
                result["ram_mib"], result["available_mib"] = value
            else:
                result[label] = value
        except (OSError, ValueError, AttributeError, IndexError):
            result["warnings"].append(label + " unavailable")
    smi = shutil.which("nvidia-smi")
    if smi:
        try:
            raw = subprocess.check_output([smi, "--query-gpu=name,memory.total,memory.free",
                                           "--format=csv,noheader,nounits"],
                                          stderr=subprocess.DEVNULL, text=True, timeout=6)
            result["nvidia"] = parse_gpu(raw)
        except (OSError, subprocess.SubprocessError, ValueError):
            result["warnings"].append("NVIDIA telemetry unavailable")
    return result


def trial(ffmpeg, probe, encoder, output):
    preset = "veryfast" if encoder == "libx264" else "p4"
    cmd = [ffmpeg, "-v", "error", "-nostdin", "-y", "-f", "lavfi", "-i",
           "testsrc2=size=1080x1920:rate=30", "-frames:v", str(FRAMES),
           "-pix_fmt", "yuv420p", "-c:v", encoder, "-preset", preset, "-b:v", "8M", str(output)]
    start = time.perf_counter()
    subprocess.run(cmd, check=True, timeout=60, capture_output=True)
    seconds = time.perf_counter() - start
    raw = subprocess.check_output([probe, "-v", "error", "-select_streams", "v:0",
        "-count_frames", "-show_entries", "stream=width,height,nb_read_frames,codec_name",
        "-of", "json", str(output)], stderr=subprocess.PIPE, timeout=30)
    stream = json.loads(raw)["streams"][0]
    if (stream["codec_name"] != "h264" or (stream["width"], stream["height"]) != SIZE
            or int(stream["nb_read_frames"]) != FRAMES):
        raise ValueError("Invalid output")
    return seconds


def benchmark():
    ffmpeg, probe = shutil.which("ffmpeg"), shutil.which("ffprobe")
    if not ffmpeg or not probe:
        return {"status": "unavailable", "reason": "Need ffmpeg and ffprobe", "results": {}}
    results = {}
    with tempfile.TemporaryDirectory() as folder:
        for encoder in ("libx264", "h264_nvenc"):
            try:
                runs = [trial(ffmpeg, probe, encoder, Path(folder) / f"{encoder}-{i}.mp4")
                        for i in range(3)]
                median = statistics.median(runs)
                results[encoder] = dict(status="passed", seconds=[round(v, 3) for v in runs],
                                        median_fps=round(FRAMES / median, 1))
            except (OSError, subprocess.SubprocessError, ValueError, KeyError, IndexError,
                    TypeError) as exc:
                results[encoder] = dict(status="failed", reason=type(exc).__name__)
    return dict(status="complete" if any(r["status"] == "passed" for r in results.values())
                else "failed", workload="90 synthetic 1080x1920 frames, 30 fps, H.264 8 Mbps",
                results=results)


def recommend(info, bench):
    valid = {k: v["median_fps"] for k, v in bench["results"].items() if v["status"] == "passed"}
    best = max(valid, key=valid.get) if valid else None
    full = best and valid[best] >= 30 and (info["available_mib"] or 0) >= 8192
    return dict(preview="1080x1920" if full else "540x960", encoder=best,
                note="Starting point for simple 30 fps previews. No CGI or quality benchmark.")


def report(measure=False):
    info = inventory()
    bench = benchmark() if measure else dict(status="not-run", results={})
    return dict(measured=info, benchmark=bench, suggested=recommend(info, bench))
