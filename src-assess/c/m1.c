#include <stdio.h>
#include <string.h>

int main(void) {
    char oldp[31], newp[31], confirm[31];

    scanf("%30s %30s %30s", oldp, newp, confirm);
    int len = strlen(newp);

    if (len < 8) {
        printf("Too short (minimum 8 characters)\n");
    } else if (strcmp(newp, oldp) == 0) {
        printf("New password must be different from the old one\n");
    } else if (strcmp(newp, confirm) != 0) {
        printf("Passwords do not match\n");
    } else {
        strcpy(oldp, newp);

        printf("Password changed\n");
        printf("Saved password: %c", oldp[0]);

        for (int i = 1; i < len - 1; i++) {
            printf("*");
        }

        printf("%c\n", oldp[len - 1]);
    }

    return 0;
}
