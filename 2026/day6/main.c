#include <limits.h>
#include <stdio.h>
#include <stdlib.h>
#include <stdbool.h>

static const int MAX_LIGHT = 3000;

typedef struct Connections {
    int conns[4];
    int count;
} Connections;

typedef struct Point {
    int x;
    int y;
} Point;

bool connected(Connections *connections, int a, int b) {
    if (connections[a].count) {
        for (int i = 0; i < connections[a].count; i++) {
            if (connections[a].conns[i] == b) {
                return true;
            }
        }
    }
    return false;
}

void connect(Connections *connections, int a, int b) {
    if (!connected(connections, a, b)) {
        connections[a].conns[connections[a].count++] = b;
        connections[b].conns[connections[b].count++] = a;
    }
}

void parse_line(char *line, Connections *connections) {
    int slots[5] = {0};
    int slot_i = 0;
    for (int i = 0; line[i] != '\0'; i++) {
        switch (line[i]) {
            case ',':
            case '-':
                slot_i++;
                break;
            case '\n':
            case ' ':
                break;
            default:
                slots[slot_i] *= 10;
                slots[slot_i] += line[i] - '0';
                break;
        }
    }
    for (int i = 1; i <= slot_i; i++) {
        connect(connections, slots[0], slots[i]);
    }
}

void find_depths(Connections *connections, int *depths, int start) {
    int *q = calloc(MAX_LIGHT, sizeof(int));
    q[0] = start;
    int q_len = 1;
    int depth = 0;
    while (q_len) {
        depth += 1;
        int new_q_len = 0;
        int *new_q = calloc(MAX_LIGHT, sizeof(int));
        for (int i = 0; i < q_len; i++) {
            int light = q[i];
            for (int j = 0; j < connections[light].count; j++) {
                int other = connections[light].conns[j];
                if (other != start && !depths[other]) {
                    new_q[new_q_len++] = other;
                    depths[other] = depth;
                }
            }
        }
        free(q);
        q = new_q;
        q_len = new_q_len;
    }
}

void find_corners(Connections *connections, int *corners) {
    int corner_i = 0;
    for (int i = 0; i < MAX_LIGHT; i++) {
        if (connections[i].count == 2) {
            corners[corner_i++] = i;
        }
    }
}

Point find_coord(int lxly, int gxly, int lxgy, int gxgy, int *corners, int **corner_depths, Connections *conns, int light) {
    int x = 0; int y = 0;
    int curr = light;
    while (conns[curr].count >= 4) {
        int n = curr;
        for (int i = 0; i < conns[curr].count; i++) {
            int next = conns[curr].conns[i];
            if (corner_depths[lxly][next] <= corner_depths[lxly][curr] &&
                corner_depths[lxgy][next] <= corner_depths[lxgy][curr] &&
                corner_depths[gxly][next] >= corner_depths[gxly][curr] &&
                corner_depths[gxgy][next] >= corner_depths[gxgy][curr]
            ) {
                curr = next;
                x++;
                break;
            }
        }
        if (n == curr) {
            return (Point){ .x = x, .y = y };
        }
    }
    
    while (curr != corners[lxly]) {
        int next = conns[curr].conns[0];
        int min_d = corner_depths[lxly][next];
        for (int i = 1; i < conns[curr].count; i++) {
            int n2 = conns[curr].conns[i];
            if (corner_depths[lxly][n2] < min_d) {
                min_d = corner_depths[lxly][n2];
                next = n2;
            }
        }
        curr = next;
        y++;
    }
    return (Point){ .x = x, .y = y };
}

int main(int argc, char **argv) {
    FILE *f = fopen(argc > 1 ? "input.txt" : "sample.txt", "r");
    
    Point p1;
    Point p2;
    Point p3;
    if (argc > 1) {
        p1 = (Point){47, 30};
        p2 = (Point){29, 59};
        p3 = (Point){56, 35};
    } else {
        p1 = (Point){11, 20};
        p2 = (Point){10, 22};
        p3 = (Point){12, 20};
    }
    
    Connections *connections = calloc(MAX_LIGHT, sizeof(Connections));
    char line[128];
    while (fgets(line, sizeof(line), f)) {
        parse_line(line, connections);
    }
    
    int corners[4];
    find_corners(connections, corners);
    int *corner_depths[4];
    for (int i = 0; i < 4; i++) {
        corner_depths[i] = calloc(MAX_LIGHT, sizeof(int));
        find_depths(connections, corner_depths[i], corners[i]);
    }

    for (int i = 1; i < MAX_LIGHT; i++) {
        if (corner_depths[0][i] == corner_depths[1][i] && corner_depths[0][i] == corner_depths[2][i] &&
            corner_depths[0][i] == corner_depths[3][i] && corner_depths[0][i]
        ) {
            printf("part 1: (light = %d, depth = %d)\n", i, corner_depths[1][i]);
            break;
        }
    }
    
    for (int i = 0; i < 4; i++) {
        for (int j = 0; j < 4; j++) {
            if (i == j) {
                continue;
            }
            for (int k = 0; k < 4; k++) {
                if (i == k || j == k) {
                    continue;
                }
                for (int m = 0; m < 4; m++) {
                    if (i == m || k == m || j == m) {
                        continue;
                    }
                    Point p1p = find_coord(i, j, k, m, corners, corner_depths, connections, 1);
                    Point p2p = find_coord(i, j, k, m, corners, corner_depths, connections, 2);
                    Point p3p = find_coord(i, j, k, m, corners, corner_depths, connections, 3);
                    
                    int d1x = p1.x - p1p.x;
                    int d2x = p2.x - p2p.x;
                    int d3x = p3.x - p3p.x;
                    int d1y = p1.y - p1p.y;
                    int d2y = p2.y - p2p.y;
                    int d3y = p3.y - p3p.y;
                    
                    if (d1x == d2x && d1x == d3x && d1y == d2y && d1y == d3y) {
                        Point t = find_coord(i, j, k, m, corners, corner_depths, connections, 2026);
                        printf("part 2: %d,%d\n", t.x + d1x, t.y + d1y);
                        return 0;
                    }
                }
            }
        }
    }
    
    return 0;
}
