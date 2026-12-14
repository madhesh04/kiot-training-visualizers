#include <stdio.h>
#include <ctype.h>

int main(void) {
    int n;
    char name[21];
    char label[21];

    scanf("%d", &n);

    for (int tool = 0; tool < n; tool++) {
        int j = 0;
        int vowels = 0;

        scanf("%20s", name);

        for (int i = 0; name[i] != '\0'; i++) {
            int ch = tolower(name[i]);

            if (ch == 'a' || ch == 'e' || ch == 'i' ||
                ch == 'o' || ch == 'u') {
                vowels++;
            } else {
                label[j] = name[i];
                j++;
            }
        }

        label[j] = '\0';

        if (j == 0) {
            printf("- %d\n", vowels);
        } else {
            printf("%s %d\n", label, vowels);
        }
    }

    return 0;
}
