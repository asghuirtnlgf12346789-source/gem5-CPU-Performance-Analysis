#include <stdio.h>

int main() {
    volatile long long sum = 0;

    for (int i = 0; i < 100000; i++) {
        sum += (long long)i * 3;
        sum -= i / 2;
    }

    printf("Result: %lld\n", sum);
    return 0;
}
