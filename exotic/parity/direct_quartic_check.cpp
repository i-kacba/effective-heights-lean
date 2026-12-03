#include <array>
#include <cmath>
#include <iostream>
#include <numeric>
#include <string>

using Integer = __int128;

bool square(Integer value) {
    if (value < 0) {
        return false;
    }
    // Floating point only supplies a seed. Both corrections and the test are exact.
    Integer root = static_cast<Integer>(std::sqrt(static_cast<long double>(value)));
    while (root * root > value) {
        --root;
    }
    while ((root + 1) * (root + 1) <= value) {
        ++root;
    }
    return root * root == value;
}

int main(int argc, char **argv) {
    if (argc != 7) {
        std::cerr << "usage: direct_quartic_check bound c0 c1 c2 c3 c4\n";
        return 2;
    }
    long long bound = std::stoll(argv[1]);
    std::array<Integer, 5> coefficient{};
    if (bound < 1 || bound > 20000) {
        return 2;
    }
    for (int i = 0; i != 5; ++i) {
        coefficient[i] = std::stoll(argv[i + 2]);
    }
    unsigned long long count = 0;
    for (long long denominator = 1; denominator <= bound; ++denominator) {
        Integer b = denominator;
        Integer b2 = b * b;
        Integer c0 = coefficient[0] * b2 * b2;
        Integer c1 = coefficient[1] * b2 * b;
        Integer c2 = coefficient[2] * b2;
        Integer c3 = coefficient[3] * b;
        for (long long numerator = -bound; numerator <= bound; ++numerator) {
            Integer a = numerator;
            Integer value = (((coefficient[4] * a + c3) * a + c2) * a + c1) * a + c0;
            if (square(value) && std::gcd(numerator, denominator) == 1) {
                ++count;
            }
        }
    }
    std::cout << "affine abscissae " << count
              << ", rational point above infinity " << square(coefficient[4]) << '\n';
}
