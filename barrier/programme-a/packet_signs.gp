\\ Exact discriminants and ordinates of the rational packet parametrizations.
signed_factor(P) = [pollead(P), factor(P)];
signs(name, a,b,c) = {
  my(A=a^3, B=b^3, C=c^3);
  print(name);
  print("D = ",signed_factor((A-B-C)^2-4*B*C));
  print("y_a/4 = ",signed_factor(A-B-C));
  print("y_b/4 = ",signed_factor(B-A-C));
  print("y_c/4 = ",signed_factor(C-A-B));
};
signs("conic",t*(t+1),t+1,t^2+t+1);
signs("identity cubic",t^3+2,3*t,t^3-1);
signs("identity cubic, second positive interval",t^3-2,3*t,t^3+1);
signs("identity line",t+1,t,1);
signs("second conic",2*t-1,1-t^2,t^2-t+1);
signs("torsion cubic",t^3+1,2*t,t^3-1);
quit;
