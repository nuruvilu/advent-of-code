#include <stdlib.h>
#include <stdio.h>

typedef struct Pair {
    int i;
    int count;
} Pair;

int compare_pairs(const void *a, const void *b) {
    Pair pa = *(const Pair *)a;
    Pair pb = *(const Pair *)b;
    
    if (pa.count > pb.count) {
        return -1;
    }
    return pa.count < pb.count;
}

int main() {
    FILE *fptr = fopen("input.txt", "r");
    char line[10];
    int *tallies = calloc(1000, sizeof(int));
    while (fgets(line, sizeof(line), fptr)) {
        int i = atoi(line);
        tallies[i]++;
    }
    Pair *pairs = malloc(1000 * sizeof(Pair));
    for (int i = 0; i < 1000; i++) {
        pairs[i] = (Pair){.i = i, .count = tallies[i]};
    }
    qsort(pairs, 1000, sizeof(Pair), compare_pairs);
    printf("part 1: %d\n", pairs[0].i * pairs[1].i * pairs[2].i);
    
    int i = 999;
    while (!pairs[--i].count);
    printf("part 2: %d\n", pairs[i].i * pairs[i - 1].i * pairs[i - 2].i);
    
    return 0;
}
