#include <stdio.h>

int main(void) {
    int n;
    int marks[10];
    int passed = 0;

    scanf("%d", &n);
    for (int i = 0; i < n; i++) {
        scanf("%d", &marks[i]);
    }

    for (int i = 0; i < n; i++) {
        if (marks[i] >= 40) {
            passed++;
        }
    }

    printf("%d\n", passed);
    return 0;
}
