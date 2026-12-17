#include <math.h>
#include <stdlib.h>
void solve(double* pos, long* cons, double* rest, double* stiff, double* comp,
           unsigned char* alive, double* inv_mass, long* color_idx, long* color_off,
           long ncolors, long ncons, int iter){
 for(int it=0; it<iter; it++){
  for(long c=0;c<ncolors;c++){
   for(long k=color_off[c]; k<color_off[c+1]; k++){
    long ci=color_idx[k]; if(!alive[ci]) continue;
    long a=cons[ci*2], b=cons[ci*2+1];
    double dx=pos[b*3]-pos[a*3], dy=pos[b*3+1]-pos[a*3+1], dz=pos[b*3+2]-pos[a*3+2];
    double dist=sqrt(dx*dx+dy*dy+dz*dz); if(dist==0) dist=1e-9;
    double stf = dist>rest[ci]? stiff[ci]:comp[ci];
    double diff=(dist-rest[ci])/dist*stf;
    double w0=inv_mass[a], w1=inv_mass[b], ws=w0+w1; if(ws==0) ws=1;
    double cx=dx*diff, cy=dy*diff, cz=dz*diff;
    pos[a*3]+=cx*w0/ws; pos[a*3+1]+=cy*w0/ws; pos[a*3+2]+=cz*w0/ws;
    pos[b*3]-=cx*w1/ws; pos[b*3+1]-=cy*w1/ws; pos[b*3+2]-=cz*w1/ws;
   }
  }
 }
}
