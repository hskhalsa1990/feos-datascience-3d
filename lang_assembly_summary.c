/* Assembly demo (TESTED): C reads the CSV, the assembly routine sum_i64 adds the
   counts. Build: gcc -O2 summary.c sum_asm.s -o summary
   The assembly sums the integer association flags, and C does the rest. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
long long sum_i64(const long long *a, long n);

int main(int argc, char **argv) {
    FILE *f = fopen(argv[1], "r");
    char line[512]; fgets(line, sizeof line, f);
    long cap = 4096, n = 0;
    long long *flags = malloc(cap * sizeof *flags);
    double sum_mw = 0, sum_eps = 0;
    while (fgets(line, sizeof line, f)) {
        char *mw = strtok(line, ","); strtok(NULL, ","); strtok(NULL, ",");
        char *eps = strtok(NULL, ","); char *as = strtok(NULL, "\r\n");
        if (!as) continue;
        sum_mw += atof(mw); sum_eps += atof(eps);
        flags[n++] = strcmp(as, "True") == 0;
    }
    long long assoc = sum_i64(flags, n);
    printf("n=%ld\n", n);
    printf("mean_molarweight=%.3f\n", sum_mw / n);
    printf("mean_epsilon_k=%.3f\n", sum_eps / n);
    printf("association_fraction=%.3f\n", (double)assoc / n);
    free(flags);
    return 0;
}
