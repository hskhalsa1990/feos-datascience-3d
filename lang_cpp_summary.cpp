// Build: g++ -std=c++17 -O2 summary.cpp -o summary   (TESTED)
// Usage: ./summary data_pcsaft_numeric.csv
#include <fstream>
#include <iomanip>
#include <iostream>
#include <sstream>
#include <string>
int main(int argc, char** argv) {
    std::ifstream in(argv[1]);
    std::string line; std::getline(in, line);
    long n = 0, assoc = 0; double mw = 0, eps = 0;
    while (std::getline(in, line)) {
        std::stringstream ss(line); std::string f[5]; int i = 0;
        while (i < 5 && std::getline(ss, f[i], ',')) ++i;
        if (i < 5) continue;
        mw += std::stod(f[0]); eps += std::stod(f[3]);
        if (f[4] == "True") ++assoc; ++n;
    }
    std::cout << std::fixed << std::setprecision(3)
              << "n=" << n << "\nmean_molarweight=" << mw / n
              << "\nmean_epsilon_k=" << eps / n
              << "\nassociation_fraction=" << (double)assoc / n << "\n";
}
