#include <stdio.h>

volatile int arr[100000];

int main() {
    long long sum = 0;

    for (int i = 0; i < 100000; i++)
        arr[i] = i;

    for (int i = 0; i < 100000; i++)
        sum += arr[i];

    printf("Result: %lld\n", sum);
    return 0;
}
