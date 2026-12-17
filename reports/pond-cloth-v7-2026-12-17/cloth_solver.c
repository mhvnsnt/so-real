#include <math.h>
#include <stdlib.h>
#include <string.h>

/* Graph-colored Gauss-Seidel PBD distance constraints (v3, unchanged math). */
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

/* ---------- exact body-mesh collision (point-triangle, uniform grid) ----------
   Broad phase: triangles inserted into a uniform grid by AABB (built once).
   Narrow phase: exact closest point on triangle; signed distance from the
   triangle normal. Particles closer than their fabric thickness offset are
   pushed out along the closest-point direction. This is the full-mesh
   collision layer on top of the SDF broad phase: no SDF grid error at the
   skin, no tunnelling through thin features the coarse grid smears. */
static double* g_bverts = 0;
static long*   g_btris  = 0;
static long    g_ntris  = 0;
static double  g_lo[3], g_cell;
static long    g_dims[3];
static long*   g_cell_start = 0;   /* CSR over grid cells */
static long*   g_cell_tris  = 0;

static long cell_index(long ix, long iy, long iz){
  return (ix*g_dims[1] + iy)*g_dims[2] + iz;
}
void mesh_init(double* verts, long nverts, long* tris, long ntris, double cell){
  g_bverts = verts; g_btris = tris; g_ntris = ntris; g_cell = cell;
  double hi[3] = {-1e30,-1e30,-1e30};
  g_lo[0]=g_lo[1]=g_lo[2]=1e30;
  for(long i=0;i<nverts;i++) for(int k=0;k<3;k++){
    double v = verts[i*3+k];
    if(v<g_lo[k]) g_lo[k]=v;
    if(v>hi[k]) hi[k]=v;
  }
  for(int k=0;k<3;k++){
    g_lo[k] -= cell;
    g_dims[k] = (long)((hi[k]+cell-g_lo[k])/cell)+1;
  }
  long ncells = g_dims[0]*g_dims[1]*g_dims[2];
  long* counts = calloc(ncells, sizeof(long));
  /* count tri-cell overlaps */
  for(long t=0;t<ntris;t++){
    double mn[3]={1e30,1e30,1e30}, mx[3]={-1e30,-1e30,-1e30};
    for(int v=0;v<3;v++){
      long vi = tris[t*3+v];
      for(int k=0;k<3;k++){
        double p = verts[vi*3+k];
        if(p<mn[k]) mn[k]=p;
        if(p>mx[k]) mx[k]=p;
      }
    }
    long a[3], b[3];
    for(int k=0;k<3;k++){
      a[k] = (long)((mn[k]-g_lo[k])/cell); if(a[k]<0)a[k]=0; if(a[k]>=g_dims[k])a[k]=g_dims[k]-1;
      b[k] = (long)((mx[k]-g_lo[k])/cell); if(b[k]<0)b[k]=0; if(b[k]>=g_dims[k])b[k]=g_dims[k]-1;
    }
    for(long ix=a[0];ix<=b[0];ix++) for(long iy=a[1];iy<=b[1];iy++) for(long iz=a[2];iz<=b[2];iz++)
      counts[cell_index(ix,iy,iz)]++;
  }
  g_cell_start = malloc((ncells+1)*sizeof(long));
  long sum = 0;
  for(long i=0;i<ncells;i++){ g_cell_start[i]=sum; sum+=counts[i]; counts[i]=0; }
  g_cell_start[ncells]=sum;
  g_cell_tris = malloc((sum>0?sum:1)*sizeof(long));
  for(long t=0;t<ntris;t++){
    double mn[3]={1e30,1e30,1e30}, mx[3]={-1e30,-1e30,-1e30};
    for(int v=0;v<3;v++){
      long vi = tris[t*3+v];
      for(int k=0;k<3;k++){
        double p = verts[vi*3+k];
        if(p<mn[k]) mn[k]=p;
        if(p>mx[k]) mx[k]=p;
      }
    }
    long a[3], b[3];
    for(int k=0;k<3;k++){
      a[k] = (long)((mn[k]-g_lo[k])/cell); if(a[k]<0)a[k]=0; if(a[k]>=g_dims[k])a[k]=g_dims[k]-1;
      b[k] = (long)((mx[k]-g_lo[k])/cell); if(b[k]<0)b[k]=0; if(b[k]>=g_dims[k])b[k]=g_dims[k]-1;
    }
    for(long ix=a[0];ix<=b[0];ix++) for(long iy=a[1];iy<=b[1];iy++) for(long iz=a[2];iz<=b[2];iz++){
      long ci = cell_index(ix,iy,iz);
      g_cell_tris[g_cell_start[ci]+counts[ci]++] = t;
    }
  }
  free(counts);
}

/* closest point on triangle abc to p, written to out; returns dist2 */
static double closest_tri(const double* p, const double* a, const double* b,
                          const double* c, double* out){
  double ab[3]={b[0]-a[0],b[1]-a[1],b[2]-a[2]};
  double ac[3]={c[0]-a[0],c[1]-a[1],c[2]-a[2]};
  double ap[3]={p[0]-a[0],p[1]-a[1],p[2]-a[2]};
  double d1=ab[0]*ap[0]+ab[1]*ap[1]+ab[2]*ap[2];
  double d2=ac[0]*ap[0]+ac[1]*ap[1]+ac[2]*ap[2];
  if(d1<=0 && d2<=0){ out[0]=a[0];out[1]=a[1];out[2]=a[2]; }
  else {
    double bp[3]={p[0]-b[0],p[1]-b[1],p[2]-b[2]};
    double d3=ab[0]*bp[0]+ab[1]*bp[1]+ab[2]*bp[2];
    double d4=ac[0]*bp[0]+ac[1]*bp[1]+ac[2]*bp[2];
    if(d3>=0 && d4<=d3){ out[0]=b[0];out[1]=b[1];out[2]=b[2]; }
    else {
      double vc=d1*d4-d3*d2;
      if(vc<=0 && d1>=0 && d3<=0){
        double v=d1/(d1-d3);
        out[0]=a[0]+v*ab[0]; out[1]=a[1]+v*ab[1]; out[2]=a[2]+v*ab[2];
      } else {
        double cp[3]={p[0]-c[0],p[1]-c[1],p[2]-c[2]};
        double d5=ab[0]*cp[0]+ab[1]*cp[1]+ab[2]*cp[2];
        double d6=ac[0]*cp[0]+ac[1]*cp[1]+ac[2]*cp[2];
        if(d6>=0 && d5<=d6){ out[0]=c[0];out[1]=c[1];out[2]=c[2]; }
        else {
          double vb=d5*d2-d1*d6;
          if(vb<=0 && d2>=0 && d6<=0){
            double w=d2/(d2-d6);
            out[0]=a[0]+w*ac[0]; out[1]=a[1]+w*ac[1]; out[2]=a[2]+w*ac[2];
          } else {
            double va=d3*d6-d5*d4;
            if(va<=0 && (d4-d3)>=0 && (d5-d6)>=0){
              double w=(d4-d3)/((d4-d3)+(d5-d6));
              out[0]=b[0]+w*(c[0]-b[0]); out[1]=b[1]+w*(c[1]-b[1]); out[2]=b[2]+w*(c[2]-b[2]);
            } else {
              double denom=1.0/(va+vb+vc);
              double v=vb*denom, w=vc*denom;
              out[0]=a[0]+ab[0]*v+ac[0]*w;
              out[1]=a[1]+ab[1]*v+ac[1]*w;
              out[2]=a[2]+ab[2]*v+ac[2]*w;
            }
          }
        }
      }
    }
  }
  double dx=p[0]-out[0], dy=p[1]-out[1], dz=p[2]-out[2];
  return dx*dx+dy*dy+dz*dz;
}

/* Push subset particles out of the body mesh to their thickness offset.
   Returns number of particles corrected. Only corrects when the signed
   distance is below thickness and above -0.06 (deep-inside particles are
   left to the SDF layer, which knows the global inside/outside). */
long mesh_collide(double* pos, long* idx, long nidx, double* thick,
                  double* inv_mass){
  long corrected = 0;
  for(long ii=0;ii<nidx;ii++){
    long i = idx[ii];
    if(inv_mass[i]==0) continue;
    double* p = pos + i*3;
    long c[3];
    int outside = 0;
    for(int k=0;k<3;k++){
      c[k] = (long)((p[k]-g_lo[k])/g_cell);
      if(c[k]<0 || c[k]>=g_dims[k]) outside = 1;
    }
    if(outside) continue;
    double best_d2 = 1e30; double best_cp[3]={0,0,0}; double best_n[3]={0,0,1};
    /* search own cell + neighbours (thickness << cell, 1 ring is plenty) */
    for(long ix=c[0]-1;ix<=c[0]+1;ix++){
      if(ix<0||ix>=g_dims[0]) continue;
      for(long iy=c[1]-1;iy<=c[1]+1;iy++){
        if(iy<0||iy>=g_dims[1]) continue;
        for(long iz=c[2]-1;iz<=c[2]+1;iz++){
          if(iz<0||iz>=g_dims[2]) continue;
          long ci = cell_index(ix,iy,iz);
          for(long s=g_cell_start[ci]; s<g_cell_start[ci+1]; s++){
            long t = g_cell_tris[s];
            const double* a = g_bverts + g_btris[t*3+0]*3;
            const double* b = g_bverts + g_btris[t*3+1]*3;
            const double* cc = g_bverts + g_btris[t*3+2]*3;
            double cp[3];
            double d2 = closest_tri(p, a, b, cc, cp);
            if(d2 < best_d2){
              best_d2 = d2;
              best_cp[0]=cp[0]; best_cp[1]=cp[1]; best_cp[2]=cp[2];
              double ab[3]={b[0]-a[0],b[1]-a[1],b[2]-a[2]};
              double ac[3]={cc[0]-a[0],cc[1]-a[1],cc[2]-a[2]};
              best_n[0]=ab[1]*ac[2]-ab[2]*ac[1];
              best_n[1]=ab[2]*ac[0]-ab[0]*ac[2];
              best_n[2]=ab[0]*ac[1]-ab[1]*ac[0];
              double nl=sqrt(best_n[0]*best_n[0]+best_n[1]*best_n[1]+best_n[2]*best_n[2]);
              if(nl>0){ best_n[0]/=nl; best_n[1]/=nl; best_n[2]/=nl; }
            }
          }
        }
      }
    }
    if(best_d2>=1e29) continue;
    double dist = sqrt(best_d2);
    double dir[3] = {p[0]-best_cp[0], p[1]-best_cp[1], p[2]-best_cp[2]};
    double sgn = (dir[0]*best_n[0]+dir[1]*best_n[1]+dir[2]*best_n[2]) >= 0 ? 1.0 : -1.0;
    double signed_dist = sgn*dist;
    double th = thick[i];
    if(signed_dist < th && signed_dist > -0.004){
      if(dist > 1e-9){
        double push = (th - signed_dist);
        /* push along surface normal when inside, along closest dir when out */
        if(sgn > 0){
          p[0] += dir[0]/dist*push; p[1] += dir[1]/dist*push; p[2] += dir[2]/dist*push;
        } else {
          p[0] += best_n[0]*push; p[1] += best_n[1]*push; p[2] += best_n[2]*push;
        }
      } else {
        p[0] += best_n[0]*th; p[1] += best_n[1]*th; p[2] += best_n[2]*th;
      }
      corrected++;
    }
  }
  return corrected;
}

/* ---------- cloth self-collision (spatial hash) ----------
   Particles closer than min_dist (two fabric layers) are pushed apart,
   except pairs authored close in the rest shape (shell inner/outer layers,
   seam duplicates) — those are one piece of fabric, not a collision.
   Returns number of pairs resolved. */
#define SC_TABLE 32768
static long sc_head[SC_TABLE];
static long* sc_next = 0;
static long sc_cap = 0;
static unsigned long sc_hash(long ix, long iy, long iz){
  unsigned long h = (unsigned long)(ix*73856093) ^ (unsigned long)(iy*19349663)
                  ^ (unsigned long)(iz*83492791);
  return h & (SC_TABLE-1);
}
long self_collide(double* pos, double* rest, double* inv_mass, long n,
                  double min_dist){
  if(n > sc_cap){ free(sc_next); sc_next = malloc(n*sizeof(long)); sc_cap = n; }
  for(long i=0;i<SC_TABLE;i++) sc_head[i] = -1;
  double cell = min_dist;
  for(long i=0;i<n;i++){
    long ix=(long)floor(pos[i*3]/cell), iy=(long)floor(pos[i*3+1]/cell),
         iz=(long)floor(pos[i*3+2]/cell);
    unsigned long h = sc_hash(ix,iy,iz);
    sc_next[i] = sc_head[h]; sc_head[h] = i;
  }
  long resolved = 0;
  double md2 = min_dist*min_dist;
  double rest_skip2 = (min_dist*2.4)*(min_dist*2.4);
  for(long i=0;i<n;i++){
    if(inv_mass[i]==0) continue;
    long cx=(long)floor(pos[i*3]/cell), cy=(long)floor(pos[i*3+1]/cell),
         cz=(long)floor(pos[i*3+2]/cell);
    for(long ix=cx-1;ix<=cx+1;ix++) for(long iy=cy-1;iy<=cy+1;iy++)
    for(long iz=cz-1;iz<=cz+1;iz++){
      unsigned long h = sc_hash(ix,iy,iz);
      for(long j=sc_head[h]; j!=-1; j=sc_next[j]){
        if(j<=i) continue;
        long jx=(long)floor(pos[j*3]/cell), jy=(long)floor(pos[j*3+1]/cell),
             jz=(long)floor(pos[j*3+2]/cell);
        if(jx!=ix||jy!=iy||jz!=iz) continue;
        double dx=pos[j*3]-pos[i*3], dy=pos[j*3+1]-pos[i*3+1],
               dz=pos[j*3+2]-pos[i*3+2];
        double d2 = dx*dx+dy*dy+dz*dz;
        if(d2>=md2 || d2<1e-12) continue;
        double rx=rest[j*3]-rest[i*3], ry=rest[j*3+1]-rest[i*3+1],
               rz=rest[j*3+2]-rest[i*3+2];
        if(rx*rx+ry*ry+rz*rz < rest_skip2) continue; /* authored neighbours */
        double d = sqrt(d2);
        double push = (min_dist-d)/d*0.5;
        double w0=inv_mass[i], w1=inv_mass[j], ws=w0+w1;
        if(ws==0) continue;
        pos[i*3]   -= dx*push*2*w0/ws; pos[i*3+1] -= dy*push*2*w0/ws;
        pos[i*3+2] -= dz*push*2*w0/ws;
        pos[j*3]   += dx*push*2*w1/ws; pos[j*3+1] += dy*push*2*w1/ws;
        pos[j*3+2] += dz*push*2*w1/ws;
        resolved++;
      }
    }
  }
  return resolved;
}

/* ---------- v6 industry layers ----------
   1) Strain limiting (Narain et al. / Chaos / Marvelous): hard cap on edge
      strain so triangles cannot stretch into holes; fabric thins/tensions,
      only authored seam stitches may tear. Gauss-Seidel projection, only
      edges above cap are touched.
   2) Triangle area (continuum shear/area) constraint: edge-only PBD lets
      triangles collapse/shear into slivers (parts sticking behind). Area
      projection keeps fabric surface coherent.
   3) Long-range attachments (Unreal Chaos / Jolt skinned max-distance):
      particle may not move farther from its nearest anchor than geodesic
      rest distance x max_stretch; kills rubber elongation of cups/panel. */
long strain_limit(double* pos, long* cons, double* rest, unsigned char* alive,
                  double* inv_mass, long ncons, double max_strain, int iter){
  long fixed=0;
  for(int it=0; it<iter; it++){
    for(long ci=0; ci<ncons; ci++){
      if(!alive[ci]) continue;
      long a=cons[ci*2], b=cons[ci*2+1];
      double dx=pos[b*3]-pos[a*3], dy=pos[b*3+1]-pos[a*3+1], dz=pos[b*3+2]-pos[a*3+2];
      double dist=sqrt(dx*dx+dy*dy+dz*dz); if(dist<1e-12) continue;
      double cap=rest[ci]*max_strain;
      if(dist<=cap) continue;
      double diff=(dist-cap)/dist;
      double w0=inv_mass[a], w1=inv_mass[b], ws=w0+w1; if(ws==0) continue;
      pos[a*3]+=dx*diff*w0/ws; pos[a*3+1]+=dy*diff*w0/ws; pos[a*3+2]+=dz*diff*w0/ws;
      pos[b*3]-=dx*diff*w1/ws; pos[b*3+1]-=dy*diff*w1/ws; pos[b*3+2]-=dz*diff*w1/ws;
      if(it==0) fixed++;
    }
  }
  return fixed;
}
long area_solve(double* pos, long* tris, double* rest_area, double* inv_mass,
                long ntris, double stiff, double min_frac, double max_frac){
  long fixed=0;
  for(long t=0;t<ntris;t++){
    long ia=tris[t*3], ib=tris[t*3+1], ic=tris[t*3+2];
    double* a=pos+ia*3; double* b=pos+ib*3; double* c=pos+ic*3;
    double ab[3]={b[0]-a[0],b[1]-a[1],b[2]-a[2]};
    double ac[3]={c[0]-a[0],c[1]-a[1],c[2]-a[2]};
    double n[3]={ab[1]*ac[2]-ab[2]*ac[1], ab[2]*ac[0]-ab[0]*ac[2], ab[0]*ac[1]-ab[1]*ac[0]};
    double area2=sqrt(n[0]*n[0]+n[1]*n[1]+n[2]*n[2]); /* =2*area */
    double ra=rest_area[t]; if(ra<1e-12) continue;
    double target2=2*ra;
    double lo=target2*min_frac, hi=target2*max_frac;
    if(area2>=lo && area2<=hi) continue;
    double goal = area2<lo? lo:hi;
    if(area2<1e-12) continue;
    double ux=n[0]/area2, uy=n[1]/area2, uz=n[2]/area2;
    /* gradients of 2*area: ga = u x (c-b), gb = u x (a-c), gc = u x (b-a) */
    double cb[3]={c[0]-b[0],c[1]-b[1],c[2]-b[2]};
    double ac2[3]={a[0]-c[0],a[1]-c[1],a[2]-c[2]};
    double ba[3]={b[0]-a[0],b[1]-a[1],b[2]-a[2]};
    double ga[3]={uy*cb[2]-uz*cb[1], uz*cb[0]-ux*cb[2], ux*cb[1]-uy*cb[0]};
    double gb[3]={uy*ac2[2]-uz*ac2[1], uz*ac2[0]-ux*ac2[2], ux*ac2[1]-uy*ac2[0]};
    double gc[3]={uy*ba[2]-uz*ba[1], uz*ba[0]-ux*ba[2], ux*ba[1]-uy*ba[0]};
    double wa=inv_mass[ia], wb=inv_mass[ib], wc=inv_mass[ic];
    double denom=wa*(ga[0]*ga[0]+ga[1]*ga[1]+ga[2]*ga[2])
                +wb*(gb[0]*gb[0]+gb[1]*gb[1]+gb[2]*gb[2])
                +wc*(gc[0]*gc[0]+gc[1]*gc[1]+gc[2]*gc[2]);
    if(denom<1e-18) continue;
    double lam=(goal-area2)/denom*stiff;
    a[0]+=wa*lam*ga[0]; a[1]+=wa*lam*ga[1]; a[2]+=wa*lam*ga[2];
    b[0]+=wb*lam*gb[0]; b[1]+=wb*lam*gb[1]; b[2]+=wb*lam*gb[2];
    c[0]+=wc*lam*gc[0]; c[1]+=wc*lam*gc[1]; c[2]+=wc*lam*gc[2];
    fixed++;
  }
  return fixed;
}
long lra_solve(double* pos, double* anchor_pos, double* max_dist,
               double* inv_mass, long n){
  long fixed=0;
  for(long i=0;i<n;i++){
    if(inv_mass[i]==0 || max_dist[i]<=0) continue;
    double dx=pos[i*3]-anchor_pos[i*3], dy=pos[i*3+1]-anchor_pos[i*3+1],
           dz=pos[i*3+2]-anchor_pos[i*3+2];
    double d=sqrt(dx*dx+dy*dy+dz*dz);
    if(d<=max_dist[i] || d<1e-12) continue;
    double s=max_dist[i]/d;
    pos[i*3]=anchor_pos[i*3]+dx*s;
    pos[i*3+1]=anchor_pos[i*3+1]+dy*s;
    pos[i*3+2]=anchor_pos[i*3+2]+dz*s;
    fixed++;
  }
  return fixed;
}
