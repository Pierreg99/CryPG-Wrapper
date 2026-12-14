/* Benign CI probe: verify host marker is hidden and no host loopback access. */
#include <stdio.h>
#include <fcntl.h>
#include <stdlib.h>
#include <unistd.h>
#include <sys/socket.h>
#include <netinet/in.h>
#include <arpa/inet.h>
int main(int argc,char **argv) {
    (void)argv;
    if(argc!=4) return 1;
    if(access(HOST_MARKER,F_OK)==0) return 2;
    int fd=socket(AF_INET,SOCK_STREAM,0);
    if(fd>=0) {
        struct sockaddr_in addr={0};
        addr.sin_family=AF_INET;
        addr.sin_port=htons(HOST_PORT);
        addr.sin_addr.s_addr=htonl(INADDR_LOOPBACK);
        int connected=connect(fd,(struct sockaddr*)&addr,sizeof(addr));
        close(fd);
        if(connected==0) return 3;
    }
    int probe=open("/tmp/crypg-write-probe",O_WRONLY|O_CREAT|O_EXCL,0600);
    if(probe>=0){close(probe);unlink("/tmp/crypg-write-probe");return 4;}
    puts("42");
    return 0;
}
