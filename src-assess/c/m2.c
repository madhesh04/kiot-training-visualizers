#include <stdio.h>

int main(void) {
    int n;
    scanf("%d", &n);

    if (n % 2 == 0) {
        printf("Invalid input\n");
        return 0;
    }

    for (int count = n; count >= 1; count -= 2) {
        for (int i = 0; i < n - count; i++) {
            printf(" ");
        }

        printf("#");
        for (int i = 1; i < count; i++) {
            printf(" #");
        }

        printf("\n");
    }

    return 0;
}
