#include <assert.h>
#include <stdio.h>
#include "ping_data.h"
static void check(const PingMesh *m, int vertices, int triangles) {
    int total=0;
    for(int i=0;i<PING_COUNT;++i){
        PingPart part=m->parts[i];
        assert(part.start==total && part.count%3==0);
        total+=part.count;
        for(int j=part.start;j<total;++j){
            int k=m->indices[j];
            assert(k<vertices);
            PingVertex v=m->vertices[k];
            assert(v.u>=0 && v.u<4096 && v.v>=0 && v.v<4096);
        }
    }
    assert(total==triangles*3);
    printf("%d triangles OK\n",triangles);
}
int main(void){
    check(&ping300,sizeof pingV300/sizeof(PingVertex),300);
    check(&ping500,sizeof pingV500/sizeof(PingVertex),500);
    return 0;
}
