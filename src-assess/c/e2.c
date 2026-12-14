#include <stdio.h>

int main(void) {
    int n;
    int components[10];
    int total = 0;

    scanf("%d", &n);

    for (int i = 0; i < n; i++) {
        scanf("%d", &components[i]);
    }

    for (int i = 0; i < n; i++) {
        total = total + components[i];
    }

    printf("%d\n", total);
    return 0;
}
