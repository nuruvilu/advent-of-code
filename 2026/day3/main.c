#include <stdio.h>
#include <stdlib.h>

int main(int argc, char **argv) {
    FILE *f = fopen(argc > 1 ? "input.txt" : "sample.txt", "r");
    int x = 0, y = 0;
    int **map = calloc(200, sizeof(int*));
    map[0] = calloc(400, sizeof(int));
    
    int c;
    int straight = 0;
    int rotated = 0;
    while ((c = fgetc(f)) != EOF) {
        if (c == '\n') {
            map[++y] = calloc(400, sizeof(int));
            x = 0;
            continue;
        } else if (c == '#') {
            for (int dx = 0; dx <= x; dx++) {
                for (int dy = 0; dy <= y; dy++) {
                    int cx = x - dx, cy = y - dy;
                    int cx2 = cx + dy, cy2 = cy - dx;
                    int cx3 = cx2 + dx, cy3 = cy2 + dy;
                    if (cx2 >= 0 && cy2 >= 0 && cx3 >= 0 && cy3 >= 0 && map[cy][cx] && map[cy2][cx2] && map[cy3][cx3]) {
                        if (dx && dy) {
                            rotated++;
                        } else {
                            straight++;
                        }
                    }
                }
            }
            map[y][x] = 1;
        }
        x++;
    }
    printf("part 1: %d\n", straight);
    printf("part 2: %d\n", straight + rotated);
    
    return 0;
}
