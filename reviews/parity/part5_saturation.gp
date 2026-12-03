\\ Independent check of the 78 PART5 generators (part5_generators.gp, from cube-part5-generators.jsonl):
\\ the found point P and the saturated G are on the curve, G has infinite order, G's PARI height lies in
\\ the certified interval, the index bound sqrt(1.01 hhat(P)/0.074) (uniform floor 37/500) is recomputed,
\\ saturation of P to that bound + 1 reproduces G up to sign, and saturation of G to max(bound + 1, 200)
\\ leaves G unchanged. Output: [d, ok flags..., hhat(G), index of P in <G>, my bound, author's bound].
default(nbthreads, 1);
default(parisizemax, 400000000);
read("part5_generators.gp");
{
  my(bad = 0);
  foreach (GENS, row,
    my(d = row[1], P = row[2], G = row[3], lo = row[4], hi = row[5], ab = row[6]);
    my(E = ellinit([0,0,0,0,16*d]), hG = ellheight(E, G)/2, hP = ellheight(E, P)/2);
    my(B = floor(sqrt(1.01*hP/(37/500))), W = ellsaturation(E, [P], B + 1)[1], W2 = ellsaturation(E, [G], max(B + 1, 200))[1]);
    my(f1 = ellisoncurve(E, P) && ellisoncurve(E, G), f2 = ellorder(E, G) == 0, f3 = lo <= hG && hG <= hi);
    my(f4 = abs(ellheight(E, W)/2 - hG) < 1e-20 * hG, f5 = abs(ellheight(E, W2)/2 - hG) < 1e-20 * hG, f6 = B >= ab);
    if (!(f1 && f2 && f3 && f4 && f5 && f6), bad++);
    print([d, f1, f2, f3, f4, f5, f6, Str(hG), round(hP/hG), B, ab]));
  print("rows failing a check: ", bad);
}
quit;
