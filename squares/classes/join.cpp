// Read n followed by the two affine basis points, one class per line.
// Usage: join R p [q ...]. The caller checks primality and good reduction.
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <map>
#include <stdexcept>
#include <string>
#include <vector>

using I = std::int64_t;
struct Point { I x, y; };
constexpr Point infinity{-1, 0};

struct Curve {
    I n, p;

    I reduce(I x) const {
        x %= p;
        return x < 0 ? x + p : x;
    }

    I inverse(I x) const {
        if (x == 0) throw std::runtime_error("zero inverse");
        I result = 1;
        for (I power = p - 2; power; power >>= 1) {
            if (power & 1) result = result * x % p;
            x = x * x % p;
        }
        return result;
    }

    I integer(const std::string& s) const {
        I value = 0;
        for (char c : s) {
            if (c != '-') value = (10 * value + c - '0') % p;
        }
        return s.front() == '-' ? reduce(-value) : value;
    }

    Point read(const std::string& x, const std::string& y) const {
        auto sep = x.find('/');
        I denominator = sep == std::string::npos ? 1 : integer(x.substr(sep + 1));
        if (denominator == 0) return infinity;
        auto fraction = [this](const std::string& s) {
            auto k = s.find('/');
            I a = integer(s.substr(0, k));
            return k == std::string::npos ? a : a * inverse(integer(s.substr(k + 1))) % p;
        };
        return {fraction(x), fraction(y)};
    }

    Point add(Point u, Point v) const {
        if (u.x < 0) return v;
        if (v.x < 0) return u;
        I slope;
        if (u.x == v.x) {
            if (reduce(u.y + v.y) == 0) return infinity;
            slope = reduce(3 * (u.x * u.x % p) - n*n) * inverse(reduce(2*u.y)) % p;
        } else {
            slope = reduce(v.y - u.y) * inverse(reduce(v.x - u.x)) % p;
        }
        I x = reduce(slope*slope - u.x - v.x);
        return {x, reduce(slope*(u.x-x) - u.y)};
    }

    std::vector<Point> multiples(Point g, int radius) const {
        Point step = add(g, g);
        std::vector<Point> result(2*radius + 1, infinity);
        for (int i = 1; i <= radius; ++i) {
            Point point = add(result[radius+i-1], step);
            result[radius+i] = point;
            result[radius-i] = {point.x, reduce(-point.y)};
        }
        return result;
    }
};

struct Label { int a, b; };

I midpoint(I x, I z, I p) {
    I sum = x + z;
    I half = (sum + (sum & 1)*p) / 2;
    return half < p ? half : half - p;
}

bool passes(I x, I y, I z, I p) {
    int poles = (x < 0) + (y < 0) + (z < 0);
    if (poles) return poles == 3 || (poles == 2 && p % 8 != 3);
    I t = x + z - 2*y;
    return t == 0 || t == p || t == -p;
}

int main(int argc, char** argv) {
    if (argc < 3) return 2;
    const int radius = std::stoi(argv[1]);
    std::vector<I> primes;
    for (int i = 2; i < argc; ++i) primes.push_back(std::stoll(argv[i]));
    if (radius < 1 || primes.front() > (1 << 23)) return 2;
    for (I p : primes) {
        if (p < 3 || p >= (1LL << 31) || p % 2 == 0) return 2;
    }

    std::vector<Label> labels;
    for (int a = 0; a <= radius; ++a) {
        for (int b = a == 0 ? 1 : -radius; b <= radius; ++b) labels.push_back({a, b});
    }
    const int size = static_cast<int>(labels.size());
    const I p = primes.front();
    I n;
    std::string ax, ay, bx, by;
    while (std::cin >> n >> ax >> ay >> bx >> by) {
        std::vector<std::vector<I>> residues;
        for (I prime : primes) {
            if (n % prime == 0) throw std::runtime_error("bad reduction");
            Curve curve{n, prime};
            auto a = curve.multiples(curve.read(ax, ay), radius);
            auto b = curve.multiples(curve.read(bx, by), radius);
            residues.emplace_back();
            for (auto k : labels) {
                residues.back().push_back(curve.add(a[radius+k.a], b[radius+k.b]).x);
            }
        }

        const auto& x = residues.front();
        std::vector<int> head(p, -1), next(size, -1), poles;
        for (int i = 0; i < size; ++i) {
            if (x[i] < 0) {
                poles.push_back(i);
            } else {
                next[i] = head[x[i]];
                head[x[i]] = i;
            }
        }
        std::vector<std::uint64_t> count(primes.size(), 0);
        auto candidate = [&](int i, int j, int k) {
            if (j == i || j == k) return;
            ++count[0];
            for (std::size_t stage = 1; stage < primes.size(); ++stage) {
                const auto& r = residues[stage];
                if (!passes(r[i], r[j], r[k], primes[stage])) return;
                ++count[stage];
            }
            if (i > k) std::swap(i, k);
            std::cout << "hit " << n;
            for (auto a : {i, j, k}) std::cout << ' ' << labels[a].a << ' ' << labels[a].b;
            std::cout << '\n';
        };

        auto endpoints = [&](int i, int k) {
            if (x[i] < 0 && x[k] < 0) {
                if (p % 8 == 3) {
                    for (int j : poles) candidate(i, j, k);
                } else {
                    for (int j = 0; j < size; ++j) candidate(i, j, k);
                }
            } else if (x[i] < 0 || x[k] < 0) {
                if (p % 8 != 3) {
                    for (int j : poles) candidate(i, j, k);
                }
            } else {
                for (int j = head[midpoint(x[i], x[k], p)]; j >= 0; j = next[j]) {
                    candidate(i, j, k);
                }
            }
        };

        // Group endpoints by up to four secondary small-prime residues.
        // Skip a pair of bins only when no label can be its midpoint.
        std::vector<std::size_t> small;
        std::vector<std::vector<bool>> available;
        for (std::size_t t = 1; t < primes.size() && small.size() < 4; ++t) {
            if (primes[t] > 127) continue;
            small.push_back(t);
            available.emplace_back(primes[t], false);
            for (I v : residues[t]) {
                if (v >= 0) available.back()[v] = true;
            }
        }
        std::map<std::vector<I>, std::vector<int>> bins;
        for (int i = 0; i < size; ++i) {
            std::vector<I> key;
            for (auto t : small) key.push_back(residues[t][i]);
            bins[key].push_back(i);
        }
        for (auto u = bins.begin(); u != bins.end(); ++u) {
            for (auto v = u; v != bins.end(); ++v) {
                bool possible = true;
                for (std::size_t t = 0; t < small.size(); ++t) {
                    I a = u->first[t], b = v->first[t];
                    I q = primes[small[t]];
                    if ((q % 8 == 3 && (a < 0) != (b < 0)) ||
                        (a >= 0 && b >= 0 && !available[t][midpoint(a, b, q)])) {
                        possible = false;
                        break;
                    }
                }
                if (!possible) continue;
                const auto& left = u->second;
                const auto& right = v->second;
                for (std::size_t i = 0; i < left.size(); ++i) {
                    for (std::size_t k = u == v ? i+1 : 0; k < right.size(); ++k) {
                        endpoints(left[i], right[k]);
                    }
                }
            }
        }
        std::cout << "case " << n << ' ' << size << ' ' << poles.size();
        for (auto c : count) std::cout << ' ' << c;
        std::cout << std::endl;
    }
    if (!std::cin.eof()) return 2;
}
