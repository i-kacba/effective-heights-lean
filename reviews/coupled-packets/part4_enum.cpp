// Referee's independent enumerator for PART4 (torsion-free marked lattice, no
// opposite marks, packet words of sup-norm <= 2), written from the definitions.
// Shares no code with classical/coupled-packets/bounded.cpp:
//  * GL2(Z) normal frames in actual lattice coordinates: v1 = (g,0), v2 = (beta,gamma),
//    g*gamma = Delta, 0 <= beta < gamma; every board with largest pair determinant
//    Delta contains, after a basis change, an ordered pair (P,Q) with det = +Delta
//    mapped exactly to such a frame;
//  * rows assembled with the normalisation: row 0 sorted, sorted(row0) <= sorted(row1)
//    <= sorted(row2) (every board has such a row/column permutation);
//  * word table rewritten from the packet-plane classification;
//  * sign screen: with no opposite marks, the admissible positive sets are the empty
//    set and the subsets of one additive line (packet cell (r,c) has additive
//    coordinates (r+c, r-c) mod 3);
//  * orbit key: the 36 pairwise determinants, minimised over the 72 grid symmetries
//    and a global sign (complete invariant for configurations generating Z^2).
// Modes:
//   part4_enum enum DELTA            -> one line per orbit: key | board | rect
//   part4_enum key DELTA < charts    -> keys of bounded.cpp Cramer-chart boards
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <iostream>
#include <numeric>
#include <sstream>
#include <string>
#include <unordered_set>
#include <vector>

using Vec = std::array<int, 2>;
using Key = std::array<int8_t, 36>;
struct KeyHash {
  size_t operator()(const Key& k) const {
    size_t h = 1469598103934665603ull;
    for (int8_t c : k) { h ^= (uint8_t)c; h *= 1099511628211ull; }
    return h;
  }
};

static int det(const Vec& a, const Vec& b) { return a[0] * b[1] - a[1] * b[0]; }
static int igcd(int a, int b) { a = std::abs(a); b = std::abs(b); while (b) { int t = a % b; a = b; b = t; } return a; }

static const int PK[6][3] = {{0,1,2},{3,4,5},{6,7,8},{0,3,6},{1,4,7},{2,5,8}};

// word classification: returns -1 invalid, 0 allowed (no sign data),
// 1 = A, 2 = C; slot = position (0..2) of the forced positive mark for A/C.
static int word_type(const Vec& a, const Vec& b, const Vec& c, int& slot) {
  slot = -1;
  const Vec* v[3] = {&a, &b, &c};
  for (int i = 0; i < 3; i++) for (int j = i + 1; j < 3; j++)
    if ((*v[i])[0] == -(*v[j])[0] && (*v[i])[1] == -(*v[j])[1]) return -1;  // opposite
  bool ab = a == b, bc = b == c, ac = a == c;
  if (ab && bc) return -1;                                                   // all equal
  int w[3] = {det(b, c), det(c, a), det(a, b)};
  int g = igcd(igcd(w[0], w[1]), w[2]);
  if (g == 0) return (ab || bc || ac) ? 0 : -1;                             // rank one needs a repeat
  for (int& x : w) x /= g;
  int m = std::max({std::abs(w[0]), std::abs(w[1]), std::abs(w[2])});
#ifdef FULLWORD
  if (m > 2) return 0;      // Part V/VI referee build: longer words admitted, no sign data
#else
  if (m > 2) return -1;
#endif
  int s[3] = {std::abs(w[0]), std::abs(w[1]), std::abs(w[2])};
  std::sort(s, s + 3);
  if (s[0] == 0 && s[1] == 1 && s[2] == 1) {                                 // equality P = Q
    int nz[2], k = 0; for (int x : w) if (x) nz[k++] = x;
    return (nz[0] == -nz[1]) ? 0 : -1;
  }
  if (s[0] == 1 && s[1] == 1 && s[2] == 1) {                                 // A: mixed signs
    int pos = 0; for (int x : w) pos += x > 0;
    if (pos == 0 || pos == 3) return -1;
    for (int i = 0; i < 3; i++) if ((w[i] > 0) != (w[(i + 1) % 3] > 0) && (w[i] > 0) != (w[(i + 2) % 3] > 0)) slot = i;
    return 1;
  }
  if (s[0] == 0 && s[1] == 1 && s[2] == 2) {                                 // B: 2P_a = P_c
    int two = 0, one = 0; for (int x : w) { if (std::abs(x) == 2) two = x; if (std::abs(x) == 1) one = x; }
    return (two * one < 0) ? 0 : -1;
  }
  if (s[0] == 1 && s[1] == 1 && s[2] == 2) {                                 // C: 2P_a = P_b + P_c
    int t = -1, o[2], k = 0;
    for (int i = 0; i < 3; i++) { if (std::abs(w[i]) == 2) t = i; else o[k++] = w[i]; }
    if (o[0] == o[1] && o[0] * w[t] < 0) { slot = t; return 2; }
    return -1;
  }
  if (s[0] == 1 && s[1] == 2 && s[2] == 2) return 0;                         // D / octics
  return -1;
}

static int addr(int c) { return ((c / 3 + c % 3) % 3); }
static int addc(int c) { return ((c / 3 - c % 3) % 3 + 3) % 3; }
static std::vector<unsigned> LINE_MASKS;   // nonempty subsets of single additive lines

static void init_masks() {
  std::vector<unsigned> m;
  for (int ax = 0; ax < 2; ax++) for (int k = 0; k < 3; k++) {
    unsigned line = 0;
    for (int c = 0; c < 9; c++) if ((ax ? addc(c) : addr(c)) == k) line |= 1u << c;
    for (unsigned s = line; s; s = (s - 1) & line) m.push_back(s);
  }
  std::sort(m.begin(), m.end()); m.erase(std::unique(m.begin(), m.end()), m.end());
  LINE_MASKS = m;
}

static bool sign_screen(const std::array<Vec, 9>& b) {
  int nA = 0, nC = 0, rowsA = 0, colsA = 0, rowsC = 0, colsC = 0;
  int forced[9]; for (int& f : forced) f = -1;   // -1 free, 0 negative, 1 positive
  for (int k = 0; k < 6; k++) {
    int slot; int t = word_type(b[PK[k][0]], b[PK[k][1]], b[PK[k][2]], slot);
    if (t <= 0) continue;
    if (t == 1) { nA++; (k < 3 ? rowsA : colsA)++; } else { nC++; (k < 3 ? rowsC : colsC)++; }
    for (int i = 0; i < 3; i++) {
      int cell = PK[k][i], want = (i == slot);
      if (forced[cell] >= 0 && forced[cell] != want) return false;
      forced[cell] = want;
    }
  }
  if (nA && nC) return false;                       // D < 0 and D > 0
  if (nA > 2 || nC > 2 || (rowsA && colsA) || (rowsC && colsC)) return false;
  std::vector<std::pair<int,int>> eq;
  for (int i = 0; i < 9; i++) for (int j = i + 1; j < 9; j++) if (b[i] == b[j]) eq.push_back({i, j});
  std::vector<unsigned> cand = {0};
  cand.insert(cand.end(), LINE_MASKS.begin(), LINE_MASKS.end());
  for (unsigned S : cand) {
    int n = __builtin_popcount(S);
    if (nC && n != 3) continue;
    bool ok = true;
    for (int c = 0; c < 9 && ok; c++) if (forced[c] >= 0 && ((S >> c) & 1) != (unsigned)forced[c]) ok = false;
    for (auto [i, j] : eq) if (((S >> i) & 1) || ((S >> j) & 1)) ok = false;   // equal marks are negative
    if (ok) return true;
  }
  return false;
}

static int SYM[72][9];
static void init_syms() {
  int idx = 0; int r[3] = {0,1,2};
  do { int c[3] = {0,1,2};
    do { for (int t = 0; t < 2; t++) {
           for (int i = 0; i < 3; i++) for (int j = 0; j < 3; j++) {
             int rr = r[i], cc = c[j]; if (t) std::swap(rr, cc);
             SYM[idx][3 * i + j] = 3 * rr + cc;   // new cell (i,j) takes old cell (rr,cc)
           }
           idx++; }
    } while (std::next_permutation(c, c + 3));
  } while (std::next_permutation(r, r + 3));
}

static Key key_of(const std::array<Vec, 9>& b, int divide) {
  int D[9][9];
  for (int i = 0; i < 9; i++) for (int j = 0; j < 9; j++) D[i][j] = det(b[i], b[j]) / divide;
  Key best; bool have = false;
  for (int s = 0; s < 72; s++) for (int sg = -1; sg <= 1; sg += 2) {
    Key k; int n = 0;
    for (int i = 0; i < 9; i++) for (int j = i + 1; j < 9; j++) k[n++] = (int8_t)(sg * D[SYM[s][i]][SYM[s][j]]);
    if (!have || k < best) { best = k; have = true; }
  }
  return best;
}

static bool rectangle_violation(const std::array<Vec, 9>& b) {
  // additive cell (a, c) <-> packet cell (2(a+c), 2(a-c)) mod 3
  auto cell = [](int a, int c) { int pr = (2 * (a + c)) % 3, pc = ((2 * (a - c)) % 3 + 3) % 3; return 3 * pr + pc; };
  for (int i = 0; i < 3; i++) for (int k = i + 1; k < 3; k++)
    for (int j = 0; j < 3; j++) for (int l = j + 1; l < 3; l++) {
      const Vec &A = b[cell(i, j)], &B = b[cell(k, l)], &C = b[cell(i, l)], &E = b[cell(k, j)];
      if (A[0] + B[0] == C[0] + E[0] && A[1] + B[1] == C[1] + E[1]) return true;
    }
  return false;
}

struct Frame {
  int d; Vec v1, v2;
  std::vector<Vec> cand; std::vector<int> opp;
  std::vector<std::vector<char>> compat;
  std::vector<std::array<int,3>> triples;          // valid ordered packets (indices)
  std::vector<std::vector<std::vector<int>>> compl_; // completions for (a,b)
};

static void run_frame(int d, Vec v1, Vec v2, std::unordered_set<Key, KeyHash>& seen,
                      std::vector<std::string>& out, long long& boards) {
  Frame F; F.d = d; F.v1 = v1; F.v2 = v2;
  int gam = v2[1], beta = v2[0];
  for (int y = -gam; y <= gam; y++) for (int x = -4 * d - 4; x <= 4 * d + 4; x++) {
    Vec v = {x, y};
    if (!x && !y) continue;
    if (std::abs(det(v1, v)) <= d && std::abs(det(v, v2)) <= d) F.cand.push_back(v);
  }
  int n = F.cand.size();
  F.opp.assign(n, -1);
  for (int i = 0; i < n; i++) for (int j = 0; j < n; j++)
    if (F.cand[i][0] == -F.cand[j][0] && F.cand[i][1] == -F.cand[j][1]) F.opp[i] = j;
  F.compat.assign(n, std::vector<char>(n, 0));
  for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) F.compat[i][j] = std::abs(det(F.cand[i], F.cand[j])) <= d && F.opp[i] != j;
  int i1 = -1, i2 = -1;
  for (int i = 0; i < n; i++) { if (F.cand[i] == v1) i1 = i; if (F.cand[i] == v2) i2 = i; }
  F.compl_.assign(n, std::vector<std::vector<int>>(n));
  for (int a = 0; a < n; a++) for (int b = 0; b < n; b++) {
    if (!F.compat[a][b]) continue;
    for (int c = 0; c < n; c++) {
      if (!F.compat[a][c] || !F.compat[b][c]) continue;
      int slot;
      if (word_type(F.cand[a], F.cand[b], F.cand[c], slot) < 0) continue;
      F.triples.push_back({a, b, c});
      F.compl_[a][b].push_back(c);
    }
  }
  auto ms = [](std::array<int,3> t) { std::sort(t.begin(), t.end()); return t; };
  std::array<int, 9> cell;
  for (auto& r0 : F.triples) {
    if (!(r0[0] <= r0[1] && r0[1] <= r0[2])) continue;
    for (auto& r1 : F.triples) {
      if (ms(r1) < r0) continue;
      bool ok = true;
      for (int x : r0) for (int y : r1) if (!F.compat[x][y]) ok = false;
      if (!ok) continue;
      for (int j = 0; j < 3; j++) { cell[j] = r0[j]; cell[3 + j] = r1[j]; }
      int eq = 0; bool bad = false;
      for (int i = 0; i < 6; i++) for (int k = i + 1; k < 6; k++) if (cell[i] == cell[k]) {
        eq++; if (i / 3 != k / 3 && i % 3 != k % 3) bad = true;
      }
      if (bad || eq > 1) continue;
      std::vector<int> opts[3];
      for (int j = 0; j < 3; j++) {
        for (int z : F.compl_[r0[j]][r1[j]]) {
          bool good = true;
          for (int i = 0; i < 6 && good; i++) {
            if (!F.compat[z][cell[i]]) good = false;
            if (z == cell[i] && i % 3 != j) good = false;
          }
          if (good) opts[j].push_back(z);
        }
        if (opts[j].empty()) { ok = false; break; }
      }
      if (!ok) continue;
      auto ms1 = ms(r1);
      for (int a : opts[0]) for (int b : opts[1]) for (int c : opts[2]) {
        std::array<int,3> r2 = {a, b, c};
        if (!F.compat[a][b] || !F.compat[a][c] || !F.compat[b][c]) continue;
        int slot; if (word_type(F.cand[a], F.cand[b], F.cand[c], slot) < 0) continue;
        if (ms(r2) < ms1) continue;
        cell[6] = a; cell[7] = b; cell[8] = c;
        int e2 = 0; bool bad2 = false;
        for (int i = 0; i < 9; i++) for (int k = i + 1; k < 9; k++) if (cell[i] == cell[k]) {
          e2++; if (i / 3 != k / 3 && i % 3 != k % 3) bad2 = true;
        }
        if (bad2 || e2 > 1) continue;
        bool h1 = false, h2 = false;
        for (int x : cell) { if (x == i1) h1 = true; if (x == i2) h2 = true; }
        if (!h1 || !h2) continue;
        std::array<Vec, 9> bd; for (int i = 0; i < 9; i++) bd[i] = F.cand[cell[i]];
        int g = 0, mx = 0;
        for (int i = 0; i < 9; i++) for (int k = i + 1; k < 9; k++) { int t = det(bd[i], bd[k]); g = igcd(g, t); mx = std::max(mx, std::abs(t)); }
        if (g != 1 || mx != d) continue;
        boards++;
        Key k = key_of(bd, 1);
        if (seen.count(k)) continue;
        if (!sign_screen(bd)) { seen.insert(k); out.push_back(""); continue; }   // record as screened-out
        seen.insert(k);
        std::ostringstream os;
        for (int t = 0; t < 36; t++) os << (t ? " " : "") << (int)k[t];
        os << " | ";
        for (int t = 0; t < 9; t++) os << "(" << bd[t][0] << "," << bd[t][1] << ")";
        os << " | " << (rectangle_violation(bd) ? 1 : 0);
        out.push_back(os.str());
      }
    }
  }
}

int main(int argc, char** argv) {
  init_masks(); init_syms();
  std::string mode = argv[1]; int d = std::atoi(argv[2]);
  if (mode == "key") {
    std::string s;
    while (std::getline(std::cin, s)) {
      if (s.empty() || s[0] != '(') continue;
      for (char& c : s) if (c == '(' || c == ')' || c == ',') c = ' ';
      std::istringstream r(s); std::array<Vec, 9> b;
      for (auto& v : b) r >> v[0] >> v[1];
      Key k = key_of(b, d);
      for (int t = 0; t < 36; t++) std::printf(t ? " %d" : "%d", (int)k[t]);
      std::printf("\n");
    }
    return 0;
  }
  std::unordered_set<Key, KeyHash> seen; std::vector<std::string> out; long long boards = 0;
  for (int g = 1; g <= d; g++) if (d % g == 0) {
    int gam = d / g;
    for (int beta = 0; beta < gam; beta++) run_frame(d, {g, 0}, {beta, gam}, seen, out, boards);
  }
  long long pass = 0;
  for (auto& s : out) if (!s.empty()) { std::cout << s << "\n"; pass++; }
  std::cerr << "delta " << d << " boards " << boards << " orbits_before_sign " << seen.size()
            << " orbits_after_sign " << pass << std::endl;
}
