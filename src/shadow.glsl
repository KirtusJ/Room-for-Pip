#version 430
in vec3 in_pos;
in float bone;
layout(std430,binding=0) readonly buffer Bones {mat4 pose[256]; mat4 normals[256];};
uniform mat4 VP;
void main(){gl_Position=VP*pose[int(bone)]*vec4(in_pos,1.);}
