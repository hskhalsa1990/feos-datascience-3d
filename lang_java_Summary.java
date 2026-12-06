// UNTESTED here (javac missing; JRE only). Run: javac Summary.java && java Summary data_pcsaft_numeric.csv
import java.nio.file.*;
import java.util.*;

public class Summary {
    public static void main(String[] args) throws Exception {
        List<String> lines = Files.readAllLines(Paths.get(args[0]));
        double mw = 0, eps = 0; int n = 0, assoc = 0;
        for (String l : lines.subList(1, lines.size())) {
            if (l.isBlank()) continue;
            String[] f = l.split(",", -1);
            mw += Double.parseDouble(f[0]); eps += Double.parseDouble(f[3]);
            if (f[4].equals("True")) assoc++;
            n++;
        }
        System.out.printf("n=%d%n", n);
        System.out.printf(Locale.ROOT, "mean_molarweight=%.3f%n", mw / n);
        System.out.printf(Locale.ROOT, "mean_epsilon_k=%.3f%n", eps / n);
        System.out.printf(Locale.ROOT, "association_fraction=%.3f%n", (double) assoc / n);
    }
}
