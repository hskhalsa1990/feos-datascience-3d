/* Build: gcc -std=c11 -O2 summary.c -o summary    (TESTED)
   Usage: ./summary data_pcsaft_numeric.csv */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int main(int argc, char **argv) {
    if (argc < 2) { fprintf(stderr, "usage: summary <csv>\n"); return 1; }
    FILE *f = fopen(argv[1], "r");
    if (!f) { perror("fopen"); return 1; }
    char line[512];
    fgets(line, sizeof line, f);               /* header */
    long n = 0, assoc = 0;
    double sum_mw = 0, sum_eps = 0;
    while (fgets(line, sizeof line, f)) {
        char *mw = strtok(line, ",");
        strtok(NULL, ","); strtok(NULL, ",");  /* m, sigma */
        char *eps = strtok(NULL, ",");
        char *as = strtok(NULL, "\r\n");
        if (!as) continue;
        sum_mw += atof(mw);
        sum_eps += atof(eps);
        if (strcmp(as, "True") == 0) assoc++;
        n++;
    }
    fclose(f);
    printf("n=%ld\n", n);
    printf("mean_molarweight=%.3f\n", sum_mw / n);
    printf("mean_epsilon_k=%.3f\n", sum_eps / n);
    printf("association_fraction=%.3f\n", (double)assoc / n);
    return 0;
}
