#include <ctype.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int shortest_barcode(char *code, int len) {
    for (int i = 1; i < len; i++) {
        char *specified = calloc(len, sizeof(char));
        for (int j = 0; j < len; j += i) {
            for (int k = 0; k < i && k + j < len; k++) {
                if (code[k + j] != '?') {
                    if (!specified[k]) {
                        specified[k] = code[k + j];
                    } else if (specified[k] != code[k + j]) {
                        goto next_width;
                    }
                }
            }
        }
        free(specified);
        return i;
        next_width: free(specified);
    }
    return len;
}

int main(int argc, char **argv) {
    FILE *f = fopen(argc > 1 ? "input.txt" : "sample.txt", "r");
    char line[16];
    char *full = calloc(100000, sizeof(char));
    int full_len = 0;
    int part1 = 0;
    
    while (fgets(line, sizeof(line), f)) {
        int len = 0;
        while (isalpha(line[++len]) || line[len] == '?');
        
        part1 += shortest_barcode(line, len);
        strncat(full, line, len);
        full_len += len;
    }
    printf("part 1: %d\n", part1);
    printf("part 2: %d\n", shortest_barcode(full, full_len));
    
    return 0;
}
