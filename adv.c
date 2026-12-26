#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned __int128 u128;
int R,M,K,A[64],col[64],out=0,MAXOUT;
u128 fullmask;
void rec(int i,u128 masks[4]){
 if(out>=MAXOUT) return;
 if(i==K){
   u128 u=0; for(int c=0;c<R;c++)u|=masks[c];
   for(int x=1;x<=M;x++) if(!((u>>x)&1)){
     for(int j=0;j<K;j++)printf("%d",col[j]); printf(" %d\n",x); out++; return;
   }
   return;
 }
 for(int c=0;c<R;c++){
   if(c>0&&masks[c]==1&&masks[c-1]==1)continue;
   u128 old=masks[c]; masks[c]=old|((old<<A[i])&fullmask); col[i]=c;
   rec(i+1,masks); masks[c]=old;
   if(out>=MAXOUT)return;
 }
}
int main(int argc,char**argv){
 R=atoi(argv[1]);M=atoi(argv[2]);MAXOUT=atoi(argv[3]);K=argc-4;
 for(int i=0;i<K;i++)A[i]=atoi(argv[4+i]);
 fullmask=(M>=127)?~(u128)0:(((u128)1<<(M+1))-1);
 u128 masks[4]={1,1,1,1}; col[0]=0; masks[0]=1|((u128)1<<A[0]);
 rec(1,masks); return 0;
}
