/* GP helpers for fs_monodromy.py: chordal root matching and local monodromy by tracking. */
chord(a, b) = abs(a - b)/sqrt((1 + abs(a)^2)*(1 + abs(b)^2));
rts(G, z) = polroots(subst(G, y, z));
minsep(v) = { my(m = 1e9); for(i = 1, #v, for(j = i + 1, #v, m = min(m, chord(v[i], v[j])))); m };
\\ match previous roots to current ones; return permutation or 0
matchr(prev, cur) = {
  my(n = #prev, p = vector(n), used = vector(n), sep = minsep(prev), best, bj, dd);
  for(i = 1, n,
    best = 1e9; bj = 0;
    for(j = 1, n, dd = chord(prev[i], cur[j]); if(dd < best, best = dd; bj = j));
    if(used[bj] || best > sep/4, return(0));
    used[bj] = 1; p[i] = bj);
  p
};
\\ local monodromy around centre z0, radius r: permutation of the roots at z0 + r
mloop(G, z0, r) = {
  my(th = 0., h = 2*Pi/32, start = rts(G, z0 + r), prev = start, cur, p, perm = vector(#start, i, i), guard = 0);
  while(th < 2*Pi - 1e-12,
    my(hh = min(h, 2*Pi - th));
    cur = rts(G, z0 + r*exp(I*(th + hh)));
    p = matchr(prev, cur);
    if(p == 0, h = h/2; guard++; if(guard > 40, error("tracking failed")); next);
    guard = 0;
    perm = vector(#perm, i, p[perm[i]]);
    prev = cur; th += hh; h = min(h*1.5, 2*Pi/16));
  \\ final roots are prev (at z0 + r again); express as a permutation of start
  p = matchr(start, prev);
  if(p == 0, error("closing match failed"));
  my(inv = vector(#p)); for(i = 1, #p, inv[p[i]] = i);
  vector(#perm, i, inv[perm[i]])
};
cyc(p) = { my(n = #p, seen = vector(n), c = List()); for(i = 1, n, if(!seen[i], my(j = i, L = 0); while(!seen[j], seen[j] = 1; j = p[j]; L++); listput(c, L))); Vec(c) };
