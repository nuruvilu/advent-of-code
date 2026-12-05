#include <stdio.h>
#include <stdlib.h>
#include <stdbool.h>

static const size_t DISPLAY_SIZE = 10000;

enum Op {
    APPEND, MUL, DIV, REPLACE, OCT, BKSP
};

typedef struct Button {
    enum Op op;
    int a;
    int b;
} Button;

Button parse_button(char *line, int *i) {
    enum Op op = APPEND;
    int a = -1;
    int b = -1;
    while (line[++*i] != ']') {
        switch (line[*i]) {
            case 'o':
                *i += 3;
                return (Button){ .op = OCT };
            case 'b':
                *i += 4;
                return (Button){ .op = BKSP };
            case '/':
                op = DIV;
                break;
            case '*':
                op = MUL;
                break;
            case '-':
                op = REPLACE;
                ++*i;
                break;
            default:
                if (a == -1) {
                    a = line[*i] - '0';
                } else {
                    b = line[*i] - '0';
                }
                break;
        }
    }
    return (Button){ .op = op, .a = a, .b = b };
}

int press_button(Button button, int n) {
    switch (button.op) {
        case APPEND:
            return (n * 10) + button.a;
        case MUL:
            return n * button.a;
        case DIV:
            return n / button.a;
        case BKSP:
            return n / 10;
        case REPLACE: {
            char s[10];
            sprintf(s, "%d", n);
            int n2 = 0;
            for (int i = 0; s[i] != '\0'; i++) {
                n2 *= 10;
                int d = s[i] - '0';
                n2 += (d == button.a) ? button.b : d;
            }
            return n2;
        }
        case OCT: {
            char s[10];
            sprintf(s, "%o", n);
            return atoi(s);
        }
    }
}

void probe_buttons_rec(Button *buttons, int num_buttons, int *displayed, int n, int depth) {
    if (depth <= 3) {
        displayed[n] = 1;
        for (int i = 0; i < num_buttons; i++) {
            int n2 = press_button(buttons[i], n);
            probe_buttons_rec(buttons, num_buttons, displayed, n2, depth + 1);
        }
    }
}

void probe_buttons(Button *buttons, int num_buttons, int *displayed) {
    int depth = 0;
    bool pressed_distinct = true;
    while (pressed_distinct) {
        pressed_distinct = false;
        for (int i = 0; i < DISPLAY_SIZE; i++) {
            if (displayed[i]) {
                for (int j = 0; j < num_buttons; j++) {
                    int n = press_button(buttons[j], i);
                    if (n < DISPLAY_SIZE && !displayed[n]) {
                        displayed[n] = 1;
                        pressed_distinct = true;
                    }
                }
            }
        }
    }
}

int sum_displayed(int *displayed) {
    int sum = 0;
    for (int i = 0; i < DISPLAY_SIZE; i++) {
        if (displayed[i]) {
            sum += i;
        }
    }
    return sum;
}

int main(int argc, char **argv) {
    FILE *f = fopen(argc > 1 ? "input.txt" : "sample.txt", "r");
    char line[128];
    fgets(line, sizeof(line), f);
    
    Button *buttons = malloc(sizeof(Button) * 16);
    int num_buttons = 0;
    for (int i = 0; line[i] != '\0'; i++) {
        if (line[i] == '[') {
            buttons[num_buttons++] = parse_button(line, &i);
        }
    }
    
    int *displayed = calloc(DISPLAY_SIZE, sizeof(int));
    probe_buttons_rec(buttons, num_buttons, displayed, 0, 0);
    printf("part 1: %d\n", sum_displayed(displayed));
    
    probe_buttons(buttons, num_buttons, displayed);
    printf("part 2: %d\n", sum_displayed(displayed));
    
    return 0;
}
