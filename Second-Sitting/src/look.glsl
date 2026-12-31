#version 430
layout(std430,binding=1) readonly buffer Materials {vec4 paints[256];vec4 props[256];};
in vec3 world;
in vec3 normal;
flat in int mid;
in vec3 local;
out vec4 color;
uniform vec3 eye;
uniform mat4 sun;
uniform sampler2DShadow sm;
uniform vec3 contacts[5];
uniform float light;
uniform vec2 screen;
float noise(vec2 p){vec3 a=fract(p.xyx*.1031);a+=dot(a,a.yzx+33.33);return fract((a.x+a.y)*a.z);}
float sat(float x){return clamp(x,0.,1.);}
float shadow(vec3 n,float ndl){
 vec4 q=sun*vec4(world+n*.012,1.);
 vec3 uv=q.xyz/q.w*.5+.5;
 uv.z-=.00055+.0008*(1.-ndl);
 if(min(uv.x,uv.y)<.002||max(uv.x,uv.y)>.998)return 1.;
 vec2 a=vec2(.0008,0.00036),b=vec2(-.00036,.0008);
 return .25*(texture(sm,uv+vec3(a,0))+texture(sm,uv-vec3(a,0))+texture(sm,uv+vec3(b,0))+texture(sm,uv-vec3(b,0)));
}
float circle(vec2 p,float r){return 1.-smoothstep(r-.008,r+.008,length(p));}
vec3 finish(vec3 x){return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.);}
void main(){
 vec3 n=normalize(normal);
 vec3 V=normalize(eye-world); if(dot(n,V)<0)n=-n;
 vec3 L=normalize(vec3(-.42,-.64,1.));
 vec3 c=paints[mid].rgb;
 float m=paints[mid].w,r=props[mid].x,glow=props[mid].y;
 int pattern=int(props[mid].z);
 float occ=1.;
 vec3 p=world;
 if(pattern==1){
  vec2 wood=p.xy+vec2(.13,0);float k=floor(wood.y*1.6);vec2 f=fract(wood*vec2(.22,1.6)+vec2(k*.372,0));
  float plank=smoothstep(.0,.038,min(min(f.x,1.-f.x)*5.,min(f.y,1.-f.y)));
  c*= (.58+.42*plank)*(.84+.21*noise(vec2(floor(wood.x*.22+k*.372),k))+.052*sin(p.y*130.+sin(p.x*2.+k)*3.)+.038*sin(p.y*240.+p.x*2.));
 }
 if(pattern==2){
  vec2 uv=vec2(world.x+world.y,world.z);
  vec2 t=fract(uv*vec2(1.3,1.08))-.5;
  float d=abs(t.x)+abs(t.y);
  c*=.93+.09*cos(uv.x*40.84)+.21*(1.-smoothstep(.01,.027,abs(d-.38)));
  c+=vec3(.123,.064,.012)*circle(t,.044);
 }
 if(pattern==3){
  c*=.87+.14*sin(19.*p.x+sin(p.z*.96))+.03*sin(49.*p.x);
 }
 if(pattern==4){
  float a=length(local.xy);c*=.85+.22*noise(floor(local.xy*490.));
 }
 if(p.z<.18){
  for(int i=0;i<5;i++){vec2 h=(world.xy-contacts[i].xy)/contacts[i].z;occ*=1.-.64*exp(-1.95*dot(h,h));}
 }
 float ndl=sat(dot(n,L));float vis=shadow(n,ndl);
 float facing=sat(dot(n,V));
 float fall=mix(.52,1.,sat((p.z+.1)*.95));
 vec3 fill=vec3(.24,.298,.43)*(.76+.24*n.z);
 vec3 warm=vec3(1.,.75,.47);
 vec3 key=vec3(1.,.84,.69)*(1.50*ndl*mix(.15,1.,vis));
 vec3 rim=normalize(vec3(.6,.68,.46));
 vec3 refl=reflect(-V,n);
 float edge=pow(1.-facing,3.);
 vec3 lamps=vec3(0);
 for(int i=-1;i<=1;i+=2){
  vec3 D=vec3(float(i)*5.1,1.86,3.25)-p;
  lamps+=warm*(2.45*sat(dot(n,normalize(D)))/(1.+dot(D,D)));
 }
 vec3 diff=(key+fill+lamps+vec3(.36,.25,.18)*sat(dot(n,normalize(vec3(-.5,1.,.8))))+vec3(.80,.89,1.)*(.64*sat(dot(n,rim))))*fall;
 float size=mix(190.,8.,r);
 float sp=pow(sat(dot(refl,L)),size)*vis;
 float rimS=pow(sat(dot(refl,rim)),size*.66);
 float card=smoothstep(.88-r*.08,.989,dot(refl,normalize(vec3(.63,-.8,.14))));
 vec3 specBase=mix(vec3(.071),c,m);
 vec3 spec=specBase*(vec3(1.,.85,.68)*(sp*(14.-9.*r))+vec3(.70,.92,1.)*(rimS*8.+card*(1.-r)*2.4));
 spec+=mix(vec3(.16,.21,.28),c*.45,m)*edge*(.34+sat(n.z+.12));
 vec3 col=c*diff*(1.-.69*m)+spec+c*m*(.12+.34*max(0.,refl.z)+.68*pow(sat(refl.z*.5+.5),7.));
 col+=c*glow;
 col*=occ;
 vec2 z=gl_FragCoord.xy/screen-.5;
 col*=light*(1.-.78*dot(z,z));
 col=pow(finish(col*.83),vec3(.45455));
 col+=(noise(gl_FragCoord.xy)-.5)*.010;
 color=vec4(col,1.);
}
