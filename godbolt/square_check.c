/* Can a square be negative?  The compiler assumes it cannot (overflow is UB). */
int square(int x) { return x * x; }

int is_negative_square(int x) { return square(x) < 0; }
