#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned __int128 u128;
int K,R; int A[64]; int best; int bestcol[64]; int col[64];
void rec(int i,u128 masks[4]){
 if(i==K){
   u128 u=0; for(int c=0;c<R;c++) u|=masks[c];
   int m=0; while(m<120 && ((u>>(m+1))&1)) m++;
   if(m<best){best=m; memcpy(bestcol,col,sizeof col);}
   return;
 }
 // prune: even adding all remaining elements to all colours cannot cover best+1? skip
 for(int c=0;c<R;c++){
   if(c>0 && masks[c]==1 && masks[c-1]==1) continue; // empty colour symmetry (mask {0}=1)
   u128 old=masks[c];
   masks[c]=old|((old<<A[i]) & (((u128)1<<120)-1));
   col[i]=c; rec(i+1,masks); masks[c]=old;
 }
}
int main(int argc,char**argv){
 R=atoi(argv[1]); K=atoi(argv[2]);
 for(int i=0;i<K;i++) A[i]=i+1;
 best=1000000; u128 masks[4]={1,1,1,1}; col[0]=0;
 // fix A0 colour 0 via starting i=1
 masks[0]=1|(1<<1); rec(1,masks);
 printf("r=%d k=%d cover=%d col=",R,K,best);
 for(int i=0;i<K;i++) printf("%d",bestcol[i]);
 printf("\n"); return 0;
}
