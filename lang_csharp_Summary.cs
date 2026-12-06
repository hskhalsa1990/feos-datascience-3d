// UNTESTED here (no .NET). Run: dotnet run -- data_pcsaft_numeric.csv
using System;
using System.Globalization;
using System.IO;
using System.Linq;

class Summary {
    static void Main(string[] args) {
        var rows = File.ReadAllLines(args[0]).Skip(1).Where(l => l.Length > 0)
                       .Select(l => l.Split(',')).ToList();
        double n = rows.Count;
        var inv = CultureInfo.InvariantCulture;
        Console.WriteLine($"n={rows.Count}");
        Console.WriteLine("mean_molarweight=" + (rows.Sum(r => double.Parse(r[0], inv)) / n).ToString("F3", inv));
        Console.WriteLine("mean_epsilon_k=" + (rows.Sum(r => double.Parse(r[3], inv)) / n).ToString("F3", inv));
        Console.WriteLine("association_fraction=" + (rows.Count(r => r[4] == "True") / n).ToString("F3", inv));
    }
}
