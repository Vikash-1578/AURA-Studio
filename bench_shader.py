"""OpenGL 3.3 shadow map, cel materials, grid and ink pass."""
VERT = """#version 330
uniform mat4 vp, bones[12];
in vec3 pos, normal, tint;
in float joint, material;
out vec3 p,n,col;
flat out int g,m;
void main(){
    g=int(joint); m=int(material);
    mat4 b=bones[g];
    p=(b*vec4(pos,1)).xyz; n=mat3(b)*normal; col=tint;
    gl_Position=vp*vec4(p,1);
}
"""
SHADE = """#version 330
in vec3 p,n,col;
flat in int g,m;
uniform mat4 sun;
uniform sampler2DShadow depthmap;
uniform vec3 eye;
uniform float heat,flow,time;
uniform bool studio;
layout(location=0) out vec4 rgb;
layout(location=1) out vec4 geo;
float grid(vec2 q,float thickness){
    vec2 a=abs(fract(q-.5)-.5)/max(fwidth(q),vec2(.00001));
    return 1.-min(1.,min(a.x,a.y)/thickness);
}
void main(){
    vec3 V=normalize(eye-p),N=normalize(n);
    if(dot(N,V)<0.)N=-N;
    vec3 L=normalize(vec3(-4,-3,8));
    vec3 c=col;
    if(m==1 && N.z>.9){
        c=mix(c,vec3(.2,.34,.52),grid(p.xy*5.,1.05)*.59);
        c=mix(c,vec3(.15,.27,.45),grid(p.xy,2.25)*.83);
        c=mix(c,vec3(.32,.46,.64),grid(vec2(p.x+p.y,p.y-p.x)*.5,.89)*.38);
    }
    if(m==2)c+=.035*sin(38.*p.y+sin(p.x*2.));
    if(m==3 && abs(N.y)>.9)c*=.56+.44*smoothstep(.043,.055,length(fract(p.xz*2.5)-.5));
    vec3 q=(sun*vec4(p+N*.008,1)).xyz*.5+.5;
    float shade=0.;
    for(int i=-1;i<=1;i++)for(int j=-1;j<=1;j++)
        shade+=texture(depthmap,vec3(q.xy+vec2(i,j)*.00061,q.z-.0006))/9.;
    float d=max(dot(N,L),0.);
    float rim=pow(1.-abs(dot(N,V)),3.);
    float spec=pow(max(dot(N,normalize(L+V)),0.),24.);
    vec3 light=mix(vec3(.57,.65,.78),vec3(1.06,1.025,.99),(.18+.23*step(.28,d)+.35*d+.24*step(.74,d))*shade);
    if(g>0)light+=vec3(.10);
    vec3 result=c*light+rim*.085+step(.64,spec)*shade*(g>0?.19:.04);
    if(shade<.55)result*=.965+.035*sin((gl_FragCoord.x+gl_FragCoord.y)*1.05);
    if(m==4)result+=vec3(.25,.33,.38)*smoothstep(.28,.7,sin(7.*p.x+3.*p.y-time*3.));
    if(studio){
        vec3 R = reflect(-V,N);
        float metal = (g==2 || g==3 || m==5 || g>=8 || m==4) ? 1. : .08;
        float gloss = (g==6 || g==7) ? .42 : metal;
        float panel = exp(-34.*pow(abs(R.x+.29*R.y-.22),2.))
                    + .54*exp(-70.*pow(abs(R.x+.29*R.y+.53),2.));
        float band = .5+.5*cos(9.*R.z+2.*R.x);
        float grain = fract(sin(dot(floor(p.xy*vec2(31.,520.)),vec2(35.7,73.2)))*1347.);
        vec3 base = c;
        if(m==1) base = mix(vec3(.23,.38,.48),c,.59);
        if(m==4) base = vec3(.13,.29,.36);
        if(g==2 || g==3) base = vec3(.88,.44,.22);
        if(g==5 && c.r>.89) base=vec3(.83,.86,.9);
        if(g==0 && m==2) base*=.84+.06*sin(p.y*82.+3.*sin(p.x+p.y));
        float key = .35+.63*d*shade+.13*max(N.z,0.);
        vec3 bounce = vec3(.02,.055,.10)*(1.-shade);
        vec3 diffuse = base*(vec3(key)+bounce);
        vec3 env = vec3(.26,.42,.58)+.43*band+panel*vec3(.78,.83,.96);
        vec3 shine = mix(vec3(1.),base,.74*metal);
        result = mix(diffuse,base*env,.59*metal);
        result += shine*(panel*(.055+.31*gloss)+rim*.23+spec*.14)*(.4+.6*shade);
        result *= 1.+(grain-.5)*(.028+.068*metal);
        if(m==4) result+=vec3(.14,.27,.35)*panel;
        if(g==0 && m==1) result*=1.-.22*exp(-4.*length(max(abs(p.xy)-vec2(2.60,1.18),0.)));
        if(g==0 && m!=1)result*=.88;
    }
    if(m==4 || g==2 || g==3 || m==5){
        float wave=1.-smoothstep(heat-.3,heat+.16,abs(p.x));
        if(g==2) wave*=1.-smoothstep(.56,.84,p.z);
        if(g==4) wave*=1.-smoothstep(1.1,1.48,p.z);
        float strength=(g==3?.92:m==5?.52:.72)*wave;
        result=mix(result,vec3(1.,.29,.05)+.25*cos(7.*p.x-time*5.),strength);
        if(g==3) result+=.48*exp(-42.*(abs(p.x)-heat)*(abs(p.x)-heat));
    }
    if(g==0 && m==1)result*=1.-.19*exp(-3.*length(max(abs(p.xy)-vec2(2.58,1.14),0.)));
    if(g==0 && m!=1)result=mix(result,vec3(.79,.85,.85),.11);
    rgb=vec4(result,1);
    geo=vec4(N,length(eye-p));
}
"""
SCREEN = """#version 330
out vec2 uv;
void main(){
    uv=vec2((gl_VertexID<<1)&2,gl_VertexID&2);
    gl_Position=vec4(uv*2.-1.,0,1);
}
"""
INK = """#version 330
uniform sampler2D colorTex,normalTex;
uniform bool studio;
uniform float focus;
in vec2 uv;
out vec4 result;
void main(){
    vec4 a=texture(normalTex,uv);
    vec3 c=texture(colorTex,uv).rgb;
    float edge=0.;
    for(int j=0;j<4;j++){
        vec2 delta=vec2(j==0?1:j==1?-1:0,j==2?1:j==3?-1:0);
        vec4 b=texture(normalTex,uv+delta/vec2(textureSize(normalTex,0)));
        edge=max(edge,max(smoothstep(.042,.125,abs(a.w-b.w)),.72*smoothstep(.15,.76,1.-dot(a.xyz,b.xyz))));
    }
    if(studio){
        vec2 pixel = 1./vec2(textureSize(normalTex,0));
        float radius = 9.*smoothstep(1.35,4.6,a.w-focus);
        vec3 blur = c;
        float occlusion = 0.;
        for(int i=0;i<20;i++){
            float angle = float(i)*2.399963;
            vec2 ray=vec2(cos(angle),sin(angle))*sqrt((float(i)+.5)/20.)*pixel;
            float gap = a.w-texture(normalTex,uv+ray*19.).w;
            occlusion+=smoothstep(.025,.16,gap)*(1.-smoothstep(.18,.82,gap));
            if(radius>.4) blur+=texture(colorTex,uv+ray*radius).rgb;
        }
        if(radius>.4)c=blur/21.;
        c*=1.-.034*occlusion;
        c=mix(c,vec3(.033,.047,.069),.20*edge*(1.-radius/9.));
        c=clamp((c-.41)*1.08+.41,0.,1.);
    }else if(a.w>0.)c=mix(c,vec3(.045,.065,.11),.89*edge);
    float vignette=1.-.44*dot(uv-.5,uv-.5);
    c*=vignette*(1.-.77*smoothstep(.707,.965,uv.y));
    result=vec4(c,1);
}
"""
