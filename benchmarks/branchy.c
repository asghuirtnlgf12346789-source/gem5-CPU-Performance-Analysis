#include <stdio.h>

int main() {
    volatile int sum = 0;

    for (int i = 0; i < 100000; i++) {
        if (i % 3 == 0)
            sum += i;
        else
            sum -= i;
    }

    printf("Result: %d\n", sum);
    return 0;
}
