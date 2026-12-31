#version 430
in vec3 in_pos;
in vec3 in_norm;
in float bone;
in float mat;
layout(std430,binding=0) readonly buffer Bones {mat4 pose[256]; mat4 normals[256];};
uniform mat4 VP;
out vec3 world;
out vec3 normal;
flat out int mid;
out vec3 local;
void main(){
 int j=int(bone);
 vec4 p=pose[j]*vec4(in_pos,1.);
 gl_Position=VP*p;
 world=p.xyz; normal=mat3(normals[j])*in_norm; mid=int(mat);local=in_pos;
}
