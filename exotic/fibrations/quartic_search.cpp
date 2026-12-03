// Search x = (a + b*g + c*g^2 + d*g^3) / den^2 on two isogenous curves.
// Each printed candidate still needs the exact field square test in quartic_points.gp.
#include <array>
#include <charconv>
#include <iostream>
#include <limits>
#include <numeric>
#include <string_view>
#include <vector>

using Coefficients = std::array<int, 4>;

struct Place {
    int prime;
    Coefficients powers;
    std::array<std::vector<bool>, 2> allowed;
};

int mod(long long value, int prime) {
    int residue = value % prime;
    return residue < 0 ? residue + prime : residue;
}

int evaluate(const Coefficients& coefficients, const Place& place) {
    return mod(std::inner_product(coefficients.begin(), coefficients.end(),
                                  place.powers.begin(), 0LL), place.prime);
}

bool read_integer(std::string_view word, int& out) {
    const char* end = word.data() + word.size();
    auto result = std::from_chars(word.data(), end, out);
    return result.ec == std::errc{} && result.ptr == end;
}

int main(int argc, char** argv) {
    int row, height, den;
    if (argc != 4 || !read_integer(argv[1], row) || !read_integer(argv[2], height) ||
        !read_integer(argv[3], den) || row < 1 || row > 6 || height < 0 ||
        height == std::numeric_limits<int>::max() || den < 1) {
        std::cerr << "usage: quartic_search ROW(1..6) COEFFICIENT_HEIGHT DENOMINATOR\n";
        return 2;
    }
    const std::array<Coefficients, 6> models = {{
        {0,-4,-4,0}, {0,-1,0,1}, {6,4,3,-1}, {-3,1,0,-1}, {6,6,4,0}, {-5,11,-8,3}
    }};
    std::vector<Place> places;
    for (int p = 5; p <= 251; ++p) {
        bool prime = true;
        for (int d = 2; d*d <= p; ++d)
            if (p % d == 0) { prime = false; break; }
        if (!prime || den % p == 0) continue;
        std::vector<bool> square(p);
        for (int j = 0; j < p; ++j) square[j*j % p] = true;
        for (int r = 0; r < p; ++r) {
            if (mod(1LL*r*r*(r*r-r+1)+3, p) != 0) continue;
            Place place{p, {1, r, r*r % p, r*r % p*r % p}, {}};
            int b = evaluate(models[row-1], place);
            if (b == 0) continue;
            for (int side = 0; side < 2; ++side) {
                int constant = mod(1LL*b*b*(side == 0 ? 1 : -27), p);
                for (int j = 0; j < 6; ++j) constant = constant * (den % p) % p;
                place.allowed[side].resize(p);
                for (int x = 0; x < p; ++x)
                    place.allowed[side][x] = square[(1LL*x*x*x + constant) % p];
            }
            places.push_back(place);
        }
    }
    for (int d = -height; d <= height; ++d)
    for (int c = -height; c <= height; ++c)
    for (int b = -height; b <= height; ++b)
    for (int a = -height; a <= height; ++a) {
        if (a == 0 && b == 0 && c == 0 && d == 0) continue;
        int sides = 3;
        for (const Place& place : places) {
            int v = evaluate({a,b,c,d}, place);
            sides &= (place.allowed[0][v] ? 1 : 0) | (place.allowed[1][v] ? 2 : 0);
            if (sides == 0) break;
        }
        for (int side = 0; side < 2; ++side)
            if (sides & (1 << side))
                std::cout << row << ' ' << side << ' ' << den << ' ' << a << ' ' << b
                          << ' ' << c << ' ' << d << '\n';
    }
}
