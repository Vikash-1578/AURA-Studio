// Sample Rigby2D bones and a Rapier body. Project the body through a Three.js camera.
import fs from 'node:fs'
import * as THREE from 'three'
import RAPIER from '@dimforge/rapier3d-compat'
import theatre from '@theatre/core'
import {readSkeletonJson, Pose, AnimationState} from '../.aura-local/tools/rigby2d/src/core/index.js'

const scene = theatre.getProject('Aura Motion').sheet('Stage')
const cameraRig = scene.object('Camera',{distance:6, fov:38})
const sk = readSkeletonJson(JSON.parse(fs.readFileSync(new URL('./wave.json',import.meta.url),'utf8'))).skeleton
const pose = new Pose(sk), state = new AnimationState()
state.play(sk,'wave',true,0)
await RAPIER.init()
const world = new RAPIER.World({x:0,y:-9.81,z:0})
world.timestep=1/60
const ball=world.createRigidBody(RAPIER.RigidBodyDesc.dynamic().setTranslation(-1.18,1.5,0))
world.createCollider(RAPIER.ColliderDesc.ball(.16).setRestitution(.85),ball)
world.createCollider(RAPIER.ColliderDesc.cuboid(3,.1,2).setTranslation(0,-1.25,0))
const frames=[]
for(let i=0;i<90;i++){
  scene.sequence.position=i/30
  const {distance,fov}=cameraRig.value
  const camera=new THREE.PerspectiveCamera(fov,1,.1,100)
  camera.position.z=distance
  camera.updateMatrixWorld()
  state.apply(sk,pose)
  const b=ball.translation()
  const pos=new THREE.Vector3(b.x,b.y,b.z).project(camera)
  frames.push({t:i/30,arm:pose.world[1].apply([0,0]),elbow:pose.world[2].apply([0,0]),
               tip:pose.world[2].apply([48,0]),ball:[pos.x,pos.y]})
  state.update(sk,1/30)
  world.step()
  world.step()
}
world.free()
process.stdout.write(JSON.stringify(frames))
