#include <stdio.h>    // printf
#include <unistd.h>   // getpid

int main(void) {
    printf("my pid: %d\n", getpid());
    while (1) { }     // CPU-only hog: never calls the OS, never allocates memory
}
