#version 430
in vec2 uv;
uniform vec2 pixel;
uniform sampler2D plate;
uniform sampler2D depths;
uniform float focus, near, aperture;
out vec4 frag;
float z(vec2 v){return near*100./(100.-texture(depths,v).x*(100.-near));}
vec3 sampleColor(vec2 a){return texture(plate,a).rgb;}
void main(){
 vec2 u=uv;
 float d=z(u);
 vec3 c=sampleColor(u);
 float radius=clamp(aperture*abs(1.-focus/d),0.,.010);
 float ao=0.;
 vec3 sum=c*2.;float total=2.;
 vec3 glow=vec3(0.);
 float extent=clamp(.084/d,.002,.022);
 for(int i=0;i<12;i++){
  float ang=2.39996*float(i);
  vec2 j=vec2(cos(ang)*pixel.x/pixel.y,sin(ang))*sqrt((float(i)+.5)/12.);
  float dz=d-z(u+extent*j);
  ao+=smoothstep(.018,.09,dz)*(1.-smoothstep(.11,.5,dz));
  vec3 h=sampleColor(u+.022*j);glow+=max(h-vec3(.71),vec3(0.));
  if(radius>pixel.y*.32){
   vec2 v=u+radius*j;
   float w=d<focus?1.:smoothstep(-.75,-.12,z(v)-d);
   sum+=w*sampleColor(v);total+=w;
  }
 }
 c=sum/total;
 c*=1.-.64*ao/12.;
 c+=glow*.044;
 vec2 edge=uv-.5;c*=1.-.36*dot(edge,edge);
 c=mix(vec3(.04,.048,.07),vec3(1.,.977,.924),smoothstep(vec3(-.095),vec3(1.095),c));
 frag=vec4(c,1.);
}
