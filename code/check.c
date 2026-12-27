#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
// usage: check1009 n t E0  -- enumerate graphs with e>=E0 (complement <= m-E0 edges),
// report if any has triangle packing <= t (i.e. no t+1 edge-disjoint triangles)
static int n,t,E0,m;
static int eu[45],ev[45];
static uint64_t trimask[120]; static int ntri;
static uint64_t graphmask;
static int tri_present[120]; static int npres;
static int search_pack(int start,int used_count,uint64_t used){
    if(used_count==t+1) return 1;
    for(int i=start;i<npres;i++){
        uint64_t tm=trimask[tri_present[i]];
        if(!(tm&used)){
            if(search_pack(i+1,used_count+1,used|tm)) return 1;
        }
    }
    return 0;
}
static long long checked=0;
static int found=0; static uint64_t foundmask=0;
static void check_graph(uint64_t complement){
    checked++;
    graphmask = ((m==64)?~0ULL:((1ULL<<m)-1)) & ~complement;
    npres=0;
    for(int i=0;i<ntri;i++) if((trimask[i]&graphmask)==trimask[i]) tri_present[npres++]=i;
    if(!search_pack(0,0,0)){ found=1; foundmask=graphmask; }
}
static void enum_comp(int start,int chosen,int maxc,uint64_t mask){
    if(found) return;
    check_graph(mask);
    if(chosen==maxc) return;
    for(int i=start;i<m;i++){
        enum_comp(i+1,chosen+1,maxc,mask|(1ULL<<i));
        if(found) return;
    }
}
int main(int argc,char**argv){
    n=atoi(argv[1]); t=atoi(argv[2]); E0=atoi(argv[3]);
    m=0;
    for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){eu[m]=i;ev[m]=j;m++;}
    int eidx[10][10];
    for(int i=0;i<m;i++) eidx[eu[i]][ev[i]]=i;
    ntri=0;
    for(int a=0;a<n;a++)for(int b=a+1;b<n;b++)for(int c=b+1;c<n;c++){
        trimask[ntri++]=(1ULL<<eidx[a][b])|(1ULL<<eidx[a][c])|(1ULL<<eidx[b][c]);
    }
    if(E0>m){printf("n=%d t=%d E0=%d checked=0 found_nu_le_t=0\n",n,t,E0);return 0;}
    int maxc=m-E0;
    enum_comp(0,0,maxc,0);
    printf("n=%d t=%d E0=%d checked=%lld found_nu_le_t=%d",n,t,E0,checked,found);
    if(found){
        printf(" edges=");
        for(int i=0;i<m;i++) if(foundmask>>i&1) printf("(%d,%d)",eu[i],ev[i]);
    }
    printf("\n");
    return 0;
}
