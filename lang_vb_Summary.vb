' UNTESTED here (no VB.NET compiler). Run: vbc Summary.vb && Summary.exe ..\..\data\pcsaft_numeric.csv
Imports System
Imports System.IO
Imports System.Globalization

Module Summary
    Sub Main(args As String())
        Dim lines = File.ReadAllLines(args(0)).Skip(1).Where(Function(l) l.Length > 0).ToArray()
        Dim inv = CultureInfo.InvariantCulture
        Dim n = lines.Length
        Dim mw = 0.0, eps = 0.0, assoc = 0
        For Each l In lines
            Dim f = l.Split(","c)
            mw += Double.Parse(f(0), inv) : eps += Double.Parse(f(3), inv)
            If f(4) = "True" Then assoc += 1
        Next
        Console.WriteLine($"n={n}")
        Console.WriteLine("mean_molarweight=" & (mw / n).ToString("F3", inv))
        Console.WriteLine("mean_epsilon_k=" & (eps / n).ToString("F3", inv))
        Console.WriteLine("association_fraction=" & (assoc / n).ToString("F3", inv))
    End Sub
End Module
