// UNTESTED here (no valac). Build: valac --pkg glib-2.0 summary.vala -o summary
// Run: ./summary data_pcsaft_numeric.csv
int main (string[] args) {
    string text;
    try {
        FileUtils.get_contents (args[1], out text);
    } catch (FileError e) {
        stderr.printf ("%s\n", e.message);
        return 1;
    }
    var lines = text.split ("\n");
    int n = 0, assoc = 0;
    double mw = 0, eps = 0;
    for (int i = 1; i < lines.length; i++) {
        if (lines[i].length == 0) continue;
        var f = lines[i].split (",");
        mw += double.parse (f[0]);
        eps += double.parse (f[3]);
        if (f[4] == "True") assoc++;
        n++;
    }
    stdout.printf ("n=%d\n", n);
    stdout.printf ("mean_molarweight=%.3f\n", mw / n);
    stdout.printf ("mean_epsilon_k=%.3f\n", eps / n);
    stdout.printf ("association_fraction=%.3f\n", (double) assoc / n);
    return 0;
}
