// Necessary local conditions at inert primes, including bad twists and O.
// Usage: ./local_screen MAX_DELTA P1 P2 ... < bounded-output > survivors
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <sstream>
#include <string>
#include <vector>
using V=std::array<int,2>;
using B=std::array<V,9>;
using A=std::array<int,3>;
static constexpr A lines[6]={{0,1,2},{3,4,5},{6,7,8},{0,3,6},{1,4,7},{2,5,8}};
int mod(int x,int p){x%=p;return x<0?x+p:x;}
int det(V x,V y){return x[0]*y[1]-x[1]*y[0];}
int cub(int x,int p){return mod(mod(x*x,p)*x,p);}
bool rectangle_violation(const B& board){
  auto at=[](int a,int b){ return 3*((2*(a+b))%3)+mod(2*(a-b),3); };
  for(int a=0;a<3;a++)for(int b=a+1;b<3;b++)
    for(int c=0;c<3;c++)for(int d=c+1;d<3;d++){
      auto u=board[at(a,c)], v=board[at(b,d)], w=board[at(a,d)], z=board[at(b,c)];
      if(u[0]+v[0]==w[0]+z[0]&&u[1]+v[1]==w[1]+z[1])return true;
    }
  return false;
}
int inverse(int a,int p){for(int i=1;i<p;i++)if(mod(a*i,p)==1)return i;std::abort();}
std::array<int,3> egcd(int a,int b){
  if(!b)return {std::abs(a),a<0?-1:1,0};
  auto z=egcd(b,a%b);
  return {z[0],z[2],z[1]-(a/b)*z[2]};
}
B coordinates(B b,int d){
  int k=0,v=0;
  for(auto x:b){
    auto r=egcd(k,x[1]);k=r[0];v=r[1]*v+r[2]*x[0];
  }
  assert(k&&d%k==0);
  int h=d/k;
  for(auto& x:b){
    assert(x[1]%k==0);
    int y=x[1]/k;
    assert((x[0]-v*y)%h==0);
    x={(x[0]-v*y)/h,y};
  }
  return b;
}
bool formal(B b,int p){
  for(int i=0;i<=p;i++){
    V uv=i==p?V{1,0}:V{i,1};
    std::array<int,9> v;
    for(int j=0;j<9;j++)v[j]=cub(mod(b[j][0]*uv[0]+b[j][1]*uv[1],p),p);
    bool ok=true;
    for(auto l:lines)if(mod(v[l[0]]+v[l[1]]+v[l[2]],p)){ok=false;break;}
    if(ok)return true;
  }
  return false;
}
bool small_reduction(const B& b,int p,int order){
  for(int t=0;t<=order;t++){
    V uv=t==order?V{1,0}:V{t,1};
    std::array<int,9> v;
    for(int j=0;j<9;j++)v[j]=mod(b[j][0]*uv[0]+b[j][1]*uv[1],order);
    bool ok=true;
    for(auto l:lines){
      int a=v[l[0]],b=v[l[1]],c=v[l[2]];
      if(order==2){
        if((a+b+c)%2){ok=false;break;}
      }else{
        bool pos=a==1||b==1||c==1,neg=a==2||b==2||c==2;
        if(pos!=neg){ok=false;break;}
      }
    }
    if(!ok)continue;
    for(int i=0;i<=p;i++){
      V slope=i==p?V{1,0}:V{i,1};
      std::array<int,9> leading;
      for(int j=0;j<9;j++)leading[j]=mod(b[j][0]*slope[0]+b[j][1]*slope[1],p);
      ok=true;
      for(auto l:lines){
        std::array<int,3> nonzero={};
        int count=0;
        for(int j:l)if(v[j])nonzero[count++]=j;
        if(count==0){
          if(mod(cub(leading[l[0]],p)+cub(leading[l[1]],p)+cub(leading[l[2]],p),p))
            {ok=false;break;}
        }else if(count==2){
          if(mod(leading[nonzero[0]]+leading[nonzero[1]],p)){ok=false;break;}
        }else{
          assert(order==3&&count==3);
          int a=l[0],z=l[1],c=l[2];
          int single=v[a]==v[z]?c:v[a]==v[c]?z:a;
          if(leading[single]){ok=false;break;}
        }
      }
      if(ok)return true;
    }
  }
  return false;
}
V add(V a,V b,int p){
  if(a[0]<0)return b;
  if(b[0]<0)return a;
  int m;
  if(a[0]==b[0]){
    if(mod(a[1]+b[1],p)==0)return {-1,0};
    m=mod(3*a[0]*a[0]*inverse(mod(2*a[1],p),p),p);
  }else m=mod((b[1]-a[1])*inverse(mod(b[0]-a[0],p),p),p);
  int x=mod(m*m-a[0]-b[0],p);
  return {x,mod(m*(a[0]-x)-a[1],p)};
}

struct Prime{
  int p,n;
  std::vector<std::vector<bool>> valid;
  Prime(int p1):p(p1),n(p+1){
    assert(p>=5&&p%3==2);
    int ns=2;
    for(;;ns++){bool square=false;for(int a=1;a<p;a++)if(mod(a*a,p)==ns)square=true;if(!square)break;}
    for(int d:{1,ns}){
      std::vector<V> points;
      for(int y=0;y<p;y++)for(int x=0;x<p;x++)
        if(mod(y*y-cub(x,p)-d,p)==0)points.push_back({x,y});
      std::vector<V> group;
      for(auto pt:points){
        group={{-1,0}}; V x=pt;
        while(x[0]>=0){group.push_back(x);x=add(x,pt,p);}
        if((int)group.size()==n)break;
      }
      assert((int)group.size()==n);
      std::vector<bool> table(n*n*n);
      for(int i=0;i<n;i++)for(int j=0;j<n;j++)for(int l=0;l<n;l++){
        int y1=i?group[i][1]:1,y2=j?group[j][1]:1,y3=l?group[l][1]:1;
        int z1=i!=0,z2=j!=0,z3=l!=0;
        table[(i*n+j)*n+l]=mod(y1*y2*z3+y1*y3*z2+y2*y3*z1+d*z1*z2*z3,p)==0;
      }
      valid.push_back(std::move(table));
    }
  }
  bool good(B b)const{
    for(int i=0;i<n;i++)for(int j=0;j<n;j++){
      int order=n/std::gcd(n,std::gcd(i,j));
      if(order==1||order==2)continue; // formal and the small 2-subgroup
      std::array<int,9> a;
      for(int k=0;k<9;k++)a[k]=mod(b[k][0]*i+b[k][1]*j,n);
      for(int type=0;type<2;type++){
        if(type==0&&order==3)continue; // only the square twist reduces to x=0 flexes
        bool ok=true;
        for(auto l:lines)if(!valid[type][(a[l[0]]*n+a[l[1]])*n+a[l[2]]]){ok=false;break;}
        if(ok)return true;
      }
    }
    return false;
  }
};
int main(int argc,char** argv){
  int hi=argc>1?std::atoi(argv[1]):4;
  bool ledger=argc>2&&std::string(argv[2])=="--ledger";
  bool rectangles=argc>2&&std::string(argv[2])=="--rectangle-census";
  bool witnesses=rectangles&&argc==4&&std::string(argv[3])=="--witnesses";
  std::vector<Prime> primes;
  if(!rectangles)for(int i=ledger?3:2;i<argc;i++)primes.emplace_back(std::atoi(argv[i]));
  assert(rectangles||!primes.empty());
  std::string s;int d=0;
  std::vector<std::size_t> counts(rectangles?2:primes.size()+1);
  while(std::getline(std::cin,s)){
    if(s.rfind("delta ",0)==0){
      std::istringstream read(s.substr(6));read>>d;
      if(d>hi)break;
      std::fill(counts.begin(),counts.end(),0);
    }else if(s.rfind("done ",0)==0){
      std::cout<<"delta "<<d<<" counts";
      for(auto n:counts)std::cout<<" "<<n;
      std::cout<<std::endl;
    }else if(!s.empty()&&s[0]=='('){
      counts[0]++;
      std::string t=s;
      for(char& c:t)if(c=='('||c==')'||c==',')c=' ';
      std::istringstream read(t);
      B b;
      for(auto& v:b) {read>>v[0]>>v[1];assert(read);}
      if(rectangles){
        if(rectangle_violation(b)){
          counts[1]++;
          if(witnesses)std::cout<<s<<"\n";
        }
        continue;
      }
      b=coordinates(b,d);
      int k=0;
      while(k<(int)primes.size()&&(formal(b,primes[k].p)||
            small_reduction(b,primes[k].p,2)||small_reduction(b,primes[k].p,3)||
            primes[k].good(b))) counts[++k]++;
      if(k==(int)primes.size())std::cout<<s<<(ledger?"\tpass":"")<<"\n";
      else if(ledger)std::cout<<s<<"\tinert:"<<primes[k].p<<"\n";
    }
  }
  return 0;
}
