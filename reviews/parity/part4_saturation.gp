\\ The two rank-four classes: the crude index bound with the 0.074 floor is 731 and 803 (part4_search.out);
\\ saturation to 900 must leave the regulator unchanged.
default(parisizemax, 400000000);
{
foreach([1901, 2917], d,
  my(E = ellinit([0,0,0,0,16*d]), R = ellrank(E, 2), B = ellsaturation(E, R[4], 200), C = ellsaturation(E, B, 900));
  print(d, " rank ", R[1..2], "; regulator ratio after saturation to 900: ",
        matdet(ellheightmatrix(E, B)) / matdet(ellheightmatrix(E, C))));
}
quit;
