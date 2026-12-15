#include <stdio.h>

int main() {
    volatile double sum = 0.0;

    for (int i = 1; i <= 100000; i++) {
        sum += i * 1.5 / 2.3;
    }

    printf("Result: %f\n", sum);
    return 0;
}
