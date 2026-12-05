#include <stdio.h>

int main(int argc, char **argv) {
    FILE *f = fopen(argc > 1 ? "input.txt" : "sample.txt", "r");
    int c;
    int dist = 0;
    int curr = 0;
    int counts[6] = {0};
    while ((c = fgetc(f)) != EOF && c != '\n') {
        int next;
        switch (c) {
            case 'r':
                next = 0;
                break;
            case 'o':
                next = 1;
                break;
            case 'y':
                next = 2;
                break;
            case 'g':
                next = 3;
                break;
            case 'b':
                next = 4;
                break;
            case 'v':
                next = 5;
                break;
        }
        counts[next]++;
        
        int d = ((next - curr) + 6) % 6;
        dist += d ? d : 6;
        curr = next;
    }
    printf("part 1: %d\n", dist);
    
    int sum = counts[0] * 6;
    int step = 5;
    for (int i = 5; i > 0; i--) {
        if (counts[i]) {
            sum += step + (counts[i] - 1) * 6;
            step = 5;
        } else {
            step -= 1;
        }
    }
    printf("part 2: %d\n", sum);
    
    return 0;
}
