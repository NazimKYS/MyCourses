/* Lab 2: the three versions of avg, run on the inputs found by the solver.
 * Compiled with -fsanitize=undefined: each signed overflow is reported at run
 * time ("runtime error: signed integer overflow ..."). The sanitizer reports
 * each faulty line once, so the last test prints no new message.
 */
#include <stdio.h>
#include <limits.h>

int avg_A(int a, int b) { return (a + b) / 2; }
int avg_B(int a, int b) { return a + (b - a) / 2; }
int avg_C(int a, int b) { return (int)(((long long)a + b) / 2); }

static const char *check(int a, int b, int r) {
    return (a <= r && r <= b) ? "ok " : "BUG";
}

static void test(int a, int b) {
    int ra = avg_A(a, b), rb = avg_B(a, b), rc = avg_C(a, b);
    printf("a=%11d b=%11d | A=%11d %s | B=%11d %s | C=%11d %s\n",
           a, b, ra, check(a, b, ra), rb, check(a, b, rb), rc, check(a, b, rc));
}

int main(void) {
    test(2, 4);                  /* an ordinary test: everybody passes      */
    test(1 << 30, 1 << 30);      /* a + b overflows: breaks A               */
    test(INT_MIN, 0);            /* b - a overflows: breaks B               */
    test(INT_MIN, INT_MAX - 1);  /* b - a overflows again: B fails; A is fine */
    return 0;
}
