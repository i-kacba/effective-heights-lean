/* Independent exact sieve for the Ramanujan line (referee's implementation).

   Question: are there coprime integers N > 0, D > 0 such that, for every c in a
   list of shifts, N^3 + c*D^3 is the cube of an integer?  For the t = 1/3 line,
   s = (N/D)^3 and the shifts are 999, -46657, -47385 (the cells s, s+999,
   47385-s, 46657-s; a sign change of a root absorbs the minus sign).

   Usage:  part2_sieve STEP DMAX RATIO [c1 c2 ...]
     D runs over the multiples of STEP up to DMAX, N over 0 < N < RATIO*D.
     Default shifts: 999 -46657 -47385.

   The primes are chosen here, independently of the author's script: primes
   p = 1 (mod 3) in [100, 4000] NOT used by the author, sorted by
   log(#affine solutions)/log(p); the first ones form a CRT modulus larger than
   RATIO*DMAX, the next 12 are filters.  A prime dividing D is skipped (no
   condition).  Survivors get an exact 128-bit cube test.  Every solution found
   is printed, with the signs of the cube roots. */
#include <math.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef __int128 i128;
typedef long long ll;

#define MAXC 8
#define MAXP 64
static ll shifts[MAXC];
static int nshift;

static ll pw(ll b, ll e, ll m) {
  ll r = 1 % m; b %= m; if (b < 0) b += m;
  while (e) { if (e & 1) r = (i128)r * b % m; b = (i128)b * b % m; e >>= 1; }
  return r;
}
static int isprime(ll n) {
  if (n < 2) return 0;
  for (ll d = 2; d * d <= n; d++) if (n % d == 0) return 0;
  return 1;
}
/* cube test in F_p, p = 1 mod 3 */
static int cube_mod(ll a, ll p) {
  a %= p; if (a < 0) a += p;
  return a == 0 || pw(a, (p - 1) / 3, p) == 1;
}
/* exact: is v (any sign) the cube of an integer? */
static int is_cube(i128 v, ll *root) {
  int neg = v < 0; if (neg) v = -v;
  long double c = cbrtl((long double)v);
  ll r = llroundl(c);
  for (ll t = r - 2; t <= r + 2; t++) {
    if (t < 0) continue;
    if ((i128)t * t * t == v) { *root = neg ? -t : t; return 1; }
  }
  return 0;
}
static ll gcdll(ll a, ll b) { while (b) { ll t = a % b; a = b; b = t; } return a < 0 ? -a : a; }

typedef struct { ll p; int n; int *aff; char *tab; double dens; } Prime;
static Prime P[MAXP];
static int np;

static void build(ll p, Prime *q) {
  q->p = p; q->aff = malloc(sizeof(int) * p); q->tab = calloc(p, 1); q->n = 0;
  for (ll x = 0; x < p; x++) {
    int ok = 1;
    for (int i = 0; i < nshift && ok; i++)
      ok = cube_mod((i128)x * x % p * x % p + shifts[i] % p + p, p);
    if (ok) { q->aff[q->n++] = (int)x; q->tab[x] = 1; }
  }
  q->dens = q->n > 1 ? log((double)q->n) / log((double)p) : 0; /* cost per digit of modulus */
}
static int cmp(const void *a, const void *b) {
  double x = ((const Prime *)a)->dens, y = ((const Prime *)b)->dens;
  return x < y ? -1 : x > y;
}

int main(int argc, char **argv) {
  if (argc < 4) { fprintf(stderr, "usage: %s STEP DMAX RATIO [shifts]\n", argv[0]); return 2; }
  ll step = atoll(argv[1]), dmax = atoll(argv[2]), ratio = atoll(argv[3]);
  if (argc > 4) { nshift = argc - 4; for (int i = 0; i < nshift; i++) shifts[i] = atoll(argv[4 + i]); }
  else { nshift = 3; shifts[0] = 999; shifts[1] = -46657; shifts[2] = -47385; }
  static const ll author[] = {61, 211, 523, 331, 271, 379, 631, 613, 967, 661, 907, 811, 367, 349};
  Prime all[700]; int na = 0;
  for (ll p = 100; p <= 4000 && na < 700; p++) {
    if (p % 3 != 1 || !isprime(p)) continue;
    int used = 0; for (unsigned i = 0; i < sizeof author / sizeof *author; i++) used |= author[i] == p;
    if (used) continue;
    build(p, &all[na++]);
  }
  qsort(all, na, sizeof *all, cmp);
  /* CRT primes until the modulus exceeds ratio*dmax, then 12 filters */
  ll M = 1; int ncrt = 0;
  while ((double)M <= (double)ratio * dmax) { P[np++] = all[ncrt]; M *= all[ncrt].p; ncrt++; }
  for (int i = 0; i < 12; i++) P[np++] = all[ncrt + i];
  printf("shifts:");
  for (int i = 0; i < nshift; i++) printf(" %lld", shifts[i]);
  printf("\n");
  printf("CRT primes (affine count):"); for (int i = 0; i < ncrt; i++) printf(" %lld(%d)", P[i].p, P[i].n);
  printf("  modulus %lld\nfilter primes:", M);
  for (int i = ncrt; i < np; i++) printf(" %lld(%d)", P[i].p, P[i].n);
  printf("\n");

  ll nD = 0, cand = 0, passed = 0, exact = 0, sols = 0;
  ll *res = malloc(sizeof(ll) * 50000000), *tmp = malloc(sizeof(ll) * 50000000);
  for (ll D = step; D <= dmax; D += step) {
    nD++;
    ll m = 1; int nr = 1; res[0] = 0;
    for (int i = 0; i < ncrt; i++) {
      ll p = P[i].p; if (D % p == 0) continue;
      ll inv = pw(m % p, p - 2, p), Dm = D % p; int nt = 0;
      for (int k = 0; k < P[i].n; k++) {
        ll v = (ll)P[i].aff[k] * Dm % p;           /* N = x*D mod p */
        for (int j = 0; j < nr; j++) {
          ll r = res[j], t = ((v - r % p) % p + p) % p * inv % p;
          tmp[nt++] = r + m * t;
        }
      }
      memcpy(res, tmp, sizeof(ll) * nt); nr = nt; m *= p;
    }
    ll Dinv[MAXP];
    for (int i = ncrt; i < np; i++) Dinv[i] = D % P[i].p ? pw(D, P[i].p - 2, P[i].p) : -1;
    ll top = ratio * D;
    for (int j = 0; j < nr; j++)
      for (ll N = res[j]; N < top; N += m) {
        if (N == 0) continue;
        cand++;
        int ok = 1;
        for (int i = ncrt; i < np && ok; i++)
          if (Dinv[i] >= 0) ok = P[i].tab[(i128)(N % P[i].p) * Dinv[i] % P[i].p];
        if (!ok) continue;
        passed++;
        if (gcdll(N, D) != 1) continue;
        exact++;
        i128 N3 = (i128)N * N * N, D3 = (i128)D * D * D;
        ll roots[MAXC]; int all_ok = 1;
        for (int i = 0; i < nshift && all_ok; i++) all_ok = is_cube(N3 + shifts[i] * D3, &roots[i]);
        if (all_ok) {
          sols++;
          printf("SOLUTION N=%lld D=%lld roots:", N, D);
          for (int i = 0; i < nshift; i++) printf(" %lld", roots[i]);
          printf("\n");
        }
      }
  }
  printf("denominators %lld, CRT candidates %lld, passed filters %lld, exact tests %lld, solutions %lld\n",
         nD, cand, passed, exact, sols);
  return 0;
}
