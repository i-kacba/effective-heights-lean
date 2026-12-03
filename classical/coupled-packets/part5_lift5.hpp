// Second residue and exact torsion discs on the two good models at 5.
// Nonzero indices are successive multiples of the generators selected
// by the finite-field point order in local_screen.cpp.
using Points = std::array<V,6>;
constexpr V infinity={-100,0};
constexpr Points square_exact={infinity,V{2,-3},V{0,-1},V{-1,0},V{0,1},V{2,3}};
constexpr Points square_25={infinity,V{2,22},V{0,24},V{24,0},V{0,1},V{2,3}};
constexpr Points nonsquare_25={infinity,V{24,1},V{23,13},V{22,0},V{23,12},V{24,24}};

int ordinate(V v){return v==infinity?1:v[1];}
int finite(V v){return v!=infinity;}
int trace_value(V u,V v,V w,int b){
  int y=ordinate(u),z=ordinate(v),t=ordinate(w);
  int a=finite(u),c=finite(v),e=finite(w);
  return y*z*e+y*t*c+z*t*a+b*a*c*e;
}
int derivative(V u,V v,V w){
  if(u==infinity)return 0;
  return 3*u[0]*u[0]*(ordinate(v)*finite(w)+ordinate(w)*finite(v));
}
int dot(Mark a,V b){return a[0]*b[0]+a[1]*b[1];}

struct GoodFivePacket{int residual;A coefficients;};
const auto second_five=[]{
  std::array<std::array<GoodFivePacket,216>,2> table{};
  for(int type=0;type<2;type++){
    const auto& group=type?nonsquare_25:square_25;
    for(int a=0;a<6;a++)for(int b=0;b<6;b++)for(int c=0;c<6;c++){
      auto x=group[a],y=group[b],z=group[c];
      int f=trace_value(x,y,z,type+1);
      table[type][36*a+6*b+c]={f%5?-1:mod(f/5,5),
                              {mod(derivative(x,y,z),5),mod(derivative(y,x,z),5),mod(derivative(z,x,y),5)}};
    }
  }
  return table;
}();

std::array<V,6> jacobian(const Board& board,const std::array<V,9>& points){
  std::array<V,6> result{};
  for(int l=0;l<6;l++){
    auto row=lines[l];
    for(int j=0;j<3;j++){
      int i=row[j];
      int c=derivative(points[i],points[row[(j+1)%3]],points[row[(j+2)%3]]);
      for(int k=0;k<2;k++)result[l][k]+=c*board[i][k];
    }
  }
  return result;
}

int cubic_five(const Board& board,const std::array<V,9>& point,A line,V slope){
  std::array<std::array<int,4>,3> y{};
  int zeros=0,t0=0;
  for(int i:line){
    int t=mod(dot(board[i],slope),5), n=mod(t*t*t,5);
    auto [x,z]=point[i];
    if(point[i]==infinity){zeros++;t0+=n;}
  }
  int j=0;
  for(int i:line)if(point[i]!=infinity){
    int t=mod(dot(board[i],slope),5);auto [x,z]=point[i];
    y[j++]={z,3*x*x*t,6*x*z*t*t,(4*z*z+6*x*x*x)*t*t*t};
  }
  if(zeros==3)return mod(-t0,5);
  if(zeros==1)return mod(y[0][3]+y[1][3]-(1+y[0][0]*y[1][0])*t0,5);
  assert(zeros==0);
  int out=0;
  for(int i=0;i<3;i++)for(int k=0;k<4;k++)out+=y[i][k]*y[(i+1)%3][3-k];
  return mod(out,5);
}

bool exact_five(const Board& board,const std::array<V,9>& pts){
  // True means this exact torsion footprint survives.
  for(auto l:lines)if(trace_value(pts[l[0]],pts[l[1]],pts[l[2]],1))return true;
  auto J=jacobian(board,pts);
  int pivot=-1;
  for(int i=0;i<6;i++)if(mod(J[i][0],5)||mod(J[i][1],5)){pivot=i;break;}
  if(pivot<0){
    if(std::any_of(J.begin(),J.end(),[](V u){return u!=V{0,0};}))return true;
    for(int t=0;t<=5;t++){
      V slope=t==5?V{1,0}:V{t,1};
      if(std::all_of(std::begin(lines),std::end(lines),[&](A l){return !cubic_five(board,pts,l,slope);}))
        return true;
    }
    return false;
  }
  V v=J[pivot];
  bool rank_two=false;
  for(V r:J){
    int n=det(v,r);
    if(mod(n,5))return false;
    rank_two|=n!=0;
  }
  if(rank_two)return true;
  int k=mod(v[0],5)?0:1;
  V s={-v[1],v[0]};
  int C=cubic_five(board,pts,lines[pivot],s);
  for(int j=0;j<6;j++)if(mod(cubic_five(board,pts,lines[j],s)*v[k]-C*J[j][k],5))return false;
  return true;
}

bool flex_five(const Board& board,const std::array<int,9>& readings){
  for(auto l:lines){
    int a=readings[l[0]],b=readings[l[1]],c=readings[l[2]];
    if(!a||!b||!c||a==b&&b==c)continue;
    int lone=a==b?l[2]:a==c?l[1]:l[0];
    for(int i:l)if(i!=lone&&!minor(board[i],board[lone])){
      int s=std::gcd(board[i][0],board[i][1]),t=std::gcd(board[lone][0],board[lone][1]);
      while(s%5==0&&t%5==0){s/=5;t/=5;}
      if(s%5&&t%5)return false;
    }
  }
  return true;
}

bool good_five(const Board& board,const std::array<int,9>& ids,int type){
  std::array<V,9> pts{};
  std::array<int,9> flex{};
  for(int i=0;i<9;i++){
    pts[i]=(type?nonsquare_25:square_exact)[ids[i]];
    if(!type&&(ids[i]==2||ids[i]==4))flex[i]=ids[i]/2;
  }
  if(!flex_five(board,flex))return false;
  std::array<A,6> system{};
  for(int j=0;j<6;j++){
    auto l=lines[j];
    auto data=second_five[type][36*ids[l[0]]+6*ids[l[1]]+ids[l[2]]];
    if(data.residual<0)return false;
    for(int i=0;i<3;i++)for(int k=0;k<2;k++)system[j][k]+=data.coefficients[i]*board[l[i]][k];
    system[j][2]=data.residual;
  }
  bool solved=false;
  for(int a=0;a<5&&!solved;a++)for(int b=0;b<5;b++)
    if(std::all_of(system.begin(),system.end(),[&](A r){return (r[0]*a+r[1]*b+r[2])%5==0;})){
      solved=true;break;
    }
  return solved&&(type||exact_five(board,pts));
}
