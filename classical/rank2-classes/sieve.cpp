// Packet sieve in a square of the certified rank-two lattice.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <string>
#include <unordered_map>
#include <vector>

using U = std::uint64_t;
struct Id { int a, b; };
struct Point { U x, y; bool origin; };
struct Record { Id id; U reading, inverse; };
struct Seed { std::int64_t x, xd, y, yd; };

struct Field {
    U p;
    U add(U x, U y) const { return (x + y >= p) ? x + y - p : x + y; }
    U sub(U x, U y) const { return (x >= y) ? x - y : x + p - y; }
    U mul(U x, U y) const { return static_cast<__uint128_t>(x) * y % p; }
    U pow(U x, U n) const {
        U result = 1;
        while (n) {
            if (n & 1) result = mul(result, x);
            x = mul(x, x);
            n >>= 1;
        }
        return result;
    }
    U residue(std::int64_t x) const { return x < 0 ? sub(0, -x % p) : x % p; }
    U rational(std::int64_t x, std::int64_t d) const {
        if (d % p == 0) throw std::runtime_error("generator denominator");
        return mul(residue(x), pow(d % p, p - 2));
    }
    std::vector<U> invert(const std::vector<U>& values) const {
        std::vector<U> result(values.size());
        U total = 1;
        for (std::size_t i = 0; i < values.size(); ++i) {
            if (values[i] == 0) throw std::runtime_error("zero in batch inversion");
            result[i] = total;
            total = mul(total, values[i]);
        }
        U inverse = pow(total, p - 2);
        for (std::size_t i = values.size(); i-- > 0;) {
            result[i] = mul(inverse, result[i]);
            inverse = mul(inverse, values[i]);
        }
        return result;
    }
};

struct Lattice {
    Field f;
    int radius;
    std::vector<Point> first, second;

    Lattice(U prime, int n, Seed a, Seed b) : f{prime}, radius(n),
        first(axis(a)), second(axis(b)) {}

    Point slope_sum(Point P, Point Q, U slope) const {
        U x = f.sub(f.sub(f.mul(slope, slope), P.x), Q.x);
        return {x, f.sub(f.mul(slope, f.sub(P.x, x)), P.y), false};
    }
    Point add(Point P, Point Q) const {
        if (P.origin) return Q;
        if (Q.origin) return P;
        if (P.x == Q.x && f.add(P.y, Q.y) == 0) return {0, 0, true};
        U num = P.x == Q.x ? f.mul(3, f.mul(P.x, P.x)) : f.sub(Q.y, P.y);
        U den = P.x == Q.x ? f.add(P.y, P.y) : f.sub(Q.x, P.x);
        return slope_sum(P, Q, f.mul(num, f.pow(den, f.p - 2)));
    }
    std::vector<Point> axis(Seed s) const {
        Point generator{f.rational(s.x, s.xd), f.rational(s.y, s.yd), false};
        std::vector<Point> points(2 * radius + 1, {0, 0, true});
        for (int i = 1; i <= radius; ++i) {
            Point P = add(points[radius + i - 1], generator);
            points[radius + i] = P;
            points[radius - i] = {P.x, f.sub(0, P.y), P.origin};
        }
        return points;
    }
    Point point(Id id) const { return add(first[id.a + radius], second[id.b + radius]); }
    static int mod72(int n) { return (n % 72 + 72) % 72; }
    std::vector<Record> coset(int a, int b, U root) const {
        std::vector<Id> ids;
        std::vector<U> den;
        for (int i = -radius + mod72(a + radius); i <= radius; i += 72) {
            for (int j = -radius + mod72(b + radius); j <= radius; j += 72) {
                if (i == 0 && j == 0) continue;
                Point P = first[i + radius], Q = second[j + radius];
                ids.push_back({i, j});
                den.push_back(P.origin || Q.origin || P.x == Q.x ? 1 : f.sub(Q.x, P.x));
            }
        }
        const auto inverse = f.invert(den);
        std::vector<U> ratios;
        for (std::size_t i = 0; i < ids.size(); ++i) {
            Point P = first[ids[i].a + radius], Q = second[ids[i].b + radius];
            Point S = P.origin || Q.origin || P.x == Q.x ? add(P, Q)
                : slope_sum(P, Q, f.mul(f.sub(Q.y, P.y), inverse[i]));
            ratios.push_back(S.origin ? 1 : f.add(S.y, root));
            ratios.push_back(S.origin ? 1 : f.sub(S.y, root));
        }
        const auto reciprocals = f.invert(ratios);
        std::vector<Record> result;
        for (std::size_t i = 0; i < ids.size(); ++i)
            result.push_back({ids[i], f.mul(ratios[2*i], reciprocals[2*i+1]),
                             f.mul(ratios[2*i+1], reciprocals[2*i])});
        return result;
    }
};

int main(int argc, char** argv) {
    if (argc != 6) return 2;
    const int d = std::stoi(argv[1]), r = std::stoi(argv[2]);
    const U p = std::stoull(argv[3]), root = std::stoull(argv[4]), q = std::stoull(argv[5]);
    const std::unordered_map<int, std::array<Seed, 2>> seeds{
        {68, {{{-8,1,24,1}, {16,1,72,1}}}},
        {181, {{{12,1,68,1}, {220,9,3572,27}}}},
        {199, {{{249,4,3955,8}, {2041,225,211589,3375}}}}
    };
    try {
        const auto seed = seeds.at(d);
        Lattice first(p, r, seed[0], seed[1]), second(q ? q : p, r, seed[0], seed[1]);
        if (first.f.mul(root, root) != 16U*d || p <= 16U*d || (q && q <= 16U*d))
            throw std::runtime_error("invalid prime or Cayley root");
        U pairs = 0, hits = 0, survivors = 0;
        auto inspect = [&](Id a, Id b, Id c) {
            ++hits;
            if (q) {
                const Point x = second.point(a), y = second.point(b), z = second.point(c);
                const auto f = second.f;
                const U X = x.origin ? 1 : x.y, Y = y.origin ? 1 : y.y, Z = z.origin ? 1 : z.y;
                const U v = (x.origin ? 0 : f.mul(Y,Z))
                          + (y.origin ? 0 : f.mul(X,Z))
                          + (z.origin ? 0 : f.mul(X,Y))
                          + (x.origin || y.origin || z.origin ? 0 : 16U*d);
                if (v % q) return;
            }
            ++survivors;
            std::cout << a.a << ' ' << a.b << ' ' << b.a << ' ' << b.b << ' ' << c.a << ' ' << c.b << '\n';
        };
        auto lookup = [](const std::vector<Record>& data, bool invert) {
            std::unordered_multimap<U, Id> table;
            table.reserve(data.size());
            for (const auto& entry : data)
                table.emplace(invert ? entry.inverse : entry.reading, entry.id);
            return table;
        };
        const auto zero = lookup(first.coset(0, 0, root), false);
        for (int a = 0; a < 72; ++a) {
            for (int b = 0; b < 72; ++b) {
                if (d == 68 ? (a % 3 != 1 || b % 3 != 2) : ((a - b + 72) % 3 != 1))
                    continue;
                const auto coset = first.coset(a, b, root);
                pairs += coset.size() * (coset.size() - (coset.empty() ? 0 : 1)) / 2;
                for (std::size_t i = 0; i < coset.size(); ++i) {
                    for (std::size_t j = i + 1; j < coset.size(); ++j) {
                        const auto key = first.f.mul(coset[j].reading, coset[i].inverse);
                        const auto [low, high] = zero.equal_range(key);
                        for (auto k = low; k != high; ++k)
                            inspect(k->second, coset[i].id, {-coset[j].id.a, -coset[j].id.b});
                    }
                }
            }
        }
        if (d == 68) {
            const auto one = first.coset(0, -2, root);
            const auto two = first.coset(-2, 0, root);
            const auto three = lookup(first.coset(-1, -1, root), false);
            pairs += one.size() * two.size();
            for (const auto& a : one) for (const auto& b : two) {
                const auto [low, high] = three.equal_range(first.f.mul(a.inverse, b.inverse));
                for (auto k = low; k != high; ++k) inspect(a.id, b.id, k->second);
            }
        }
        std::cerr << "d=" << d << " radius=" << r << " p=" << p << " q=" << q << " pairs=" << pairs
                  << " first_hits=" << hits << " survivors=" << survivors << '\n';
    } catch (const std::exception& e) {
        std::cerr << e.what() << '\n';
        return 1;
    }
}
