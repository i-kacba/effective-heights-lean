// Streaming inert-prime sieve, in actual marked-lattice coordinates.
#define PART5_SEARCH_LIBRARY
#include "part5_search.cpp"
#include "part6_real.hpp"

// The point at O is stored as a formal parameter modulo p^2.
V add_lift(V a,V b,int p){
  int q=p*p;
  if(a[0]<0&&b[0]<0)return {-1,mod(a[1]+b[1],q)};
  if(b[0]<0)std::swap(a,b);
  if(a[0]<0)return {mod(b[0]+2*b[1]*a[1],q),mod(b[1]+mod(3*b[0]*b[0],q)*a[1],q)};
  auto [x,y]=a;
  auto [z,t]=b;
  int u,v;
  if((z-x)%p){u=t-y;v=z-x;}
  else if((t+y)%p){u=x*x+x*z+z*z;v=t+y;}
  else if((t-y)%p)return {-1,mod((z-x)*inverse(t-y,q),q)};
  else return {-1,mod((t+y)*inverse(x*x+x*z+z*z,q),q)};
  int s=mod(mod(u,q)*inverse(v,q),q);
  int w=mod(s*s-x-z,q);
  return {w,mod(s*(x-w)-y,q)};
}

int cubic_coefficient(const Board& board,const std::array<V,9>& pts,A line,V slope,int p){
  std::array<std::array<int,4>,3> y{};
  int count=0,t0=0;
  for(int i:line){
    int t=mod(dot(board[i],slope),p);
    auto [x,z]=pts[i];
    if(pts[i]==infinity)t0+=cub(t,p);
    else y[count++]={z,mod(3*x*x*t,p),mod(6*x*z*t*t,p),mod((4*z*z+6*x*x*x)*cub(t,p),p)};
  }
  if(!count)return mod(-t0,p);
  if(count==2)return mod(y[0][3]+y[1][3]-(1+y[0][0]*y[1][0])*t0,p);
  assert(count==3);
  int out=0;
  for(int i=0;i<3;i++)for(int k=0;k<4;k++)out+=y[i][k]*y[(i+1)%3][3-k];
  return mod(out,p);
}

bool exact_jet(const Board& board,const std::array<V,9>& pts,int p){
  for(auto l:lines)if(trace_value(pts[l[0]],pts[l[1]],pts[l[2]],1))return true;
  auto J=jacobian(board,pts);
  auto pivot=std::find_if(J.begin(),J.end(),[&](V u){return u[0]%p||u[1]%p;});
  if(pivot==J.end()){
    if(std::any_of(J.begin(),J.end(),[](V u){return u!=V{0,0};}))return true;
    for(int t=0;t<=p;t++){
      V slope=t==p?V{1,0}:V{t,1};
      if(std::all_of(std::begin(lines),std::end(lines),[&](A l){
        return !cubic_coefficient(board,pts,l,slope,p);
      }))return true;
    }
    return false;
  }
  bool higher_rank=false;
  for(V r:J){
    int n=det(*pivot,r);
    if(n%p)return false;
    higher_rank|=n!=0;
  }
  if(higher_rank)return true;
  int k=(*pivot)[0]%p?0:1;
  V slope={mod(-(*pivot)[1],p),mod((*pivot)[0],p)};
  int C=cubic_coefficient(board,pts,lines[pivot-J.begin()],slope,p);
  for(int i=0;i<6;i++)if(mod(cubic_coefficient(board,pts,lines[i],slope,p)*(*pivot)[k]-C*J[i][k],p))
    return false;
  return true;
}

struct LiftModel {
  int p,n,B;
  std::vector<V> centres;
  std::vector<GoodFivePacket> table;
  LiftModel(int p,int B):p(p),n(p+1),B(B),table(n*n*n){
    V generator={-1,0};
    std::vector<V> group;
    for(int y=0;y<p&&generator[0]<0;y++)for(int x=0;x<p;x++){
      if(mod(y*y-cub(x,p)-B,p))continue;
      V g={x,y};
      group={{-1,0}};
      for(V v=g;v[0]>=0;v=add(v,g,p))group.push_back(v);
      if(int(group.size())==n){generator=g;break;}
    }
    assert(generator[0]>=0);
    auto [x,y]=generator;
    V g={-1,0};
    for(int a=x;a<p*p&&g[0]<0;a+=p)for(int b=y;b<p*p;b+=p)
      if(!mod(b*b-cub(a,p*p)-B,p*p)){g={a,b};break;}
    assert(g[0]>=0);
    V v={-1,0};
    for(int i=0;i<p;i++)v=add_lift(v,g,p);
    assert(v[0]>=0);
    g={v[0],mod(-v[1],p*p)};
    std::vector<V> lifted;
    centres.resize(n,infinity);
    v={-1,0};
    for(int i=0;i<n;i++){
      assert((V{mod(v[0],p),mod(v[1],p)}==group[i] || (i==0&&v==V{-1,0})));
      lifted.push_back(i?v:infinity);
      if(i&&B==1)
        for(V e:square_exact)if(e!=infinity&&mod(e[0],p)==group[i][0]&&mod(e[1],p)==group[i][1])
          centres[i]=e;
      v=add_lift(v,g,p);
    }
    assert((v==V{-1,0}));
    for(int a=0;a<n;a++)for(int b=0;b<n;b++)for(int c=0;c<n;c++){
      V x0=lifted[a],y0=lifted[b],z0=lifted[c];
      int f=mod(trace_value(x0,y0,z0,B),p*p);
      auto deriv=[&](V u,V v,V w){
        if(u==infinity)return 0;
        return mod((3*mod(u[0]*u[0],p))*mod(ordinate(v)*finite(w)+ordinate(w)*finite(v),p),p);
      };
      table[(a*n+b)*n+c]={f%p?-1:f/p,{deriv(x0,y0,z0),deriv(y0,x0,z0),deriv(z0,x0,y0)}};
    }
  }
};

struct LiftPrime {
  int p,n;
  LiftModel square,nonsquare;
  LiftPrime(int p):p(p),n(p+1),square(p,1),nonsquare(p,ns(p)){}
  static int ns(int p){
    std::vector<bool> square(p);
    for(int i=0;i<p;i++)square[i*i%p]=true;
    return std::find(square.begin()+1,square.end(),false)-square.begin();
  }
  bool leading(const Board& board,const std::array<int,9>& images,int order,
               const std::vector<std::pair<Mark,int>>& tests,int a,int b,int tag)const{
    for(auto [w,i]:tests)if(!mod(dot(w,{a,b})+tag*w[2],order)&&images[i])return false;
    for(int t=0;t<=p;t++){
      V slope=t==p?V{1,0}:V{t,1};
      bool pass=true;
      for(auto line:lines){
        int locations=0,sum=0,jet=0,nocentre=0,lone=0;
        A count{};
        for(int i:line){
          int v=images[i],lead=mod(dot(board[i],slope),p);
          if(v){locations++;sum+=v;jet+=lead;count[v]++;}
          else nocentre+=cub(lead,p);
        }
        bool ok=false;
        if(!locations)ok=nocentre%p==0;
        else if(tag==-1)ok=jet%p==0;
        else if(locations==2)ok=sum==order&&jet%p==0;
        else if(locations==3&&order==3&&(sum==4||sum==5)){
          for(int i:line)if(count[images[i]]==1)lone=dot(board[i],slope);
          ok=lone%p==0;
        }
        if(!ok){pass=false;break;}
      }
      if(!pass)continue;
      if(tag!=-1)for(auto [w,i]:tests)
        if(!mod(dot(w,{a,b})+tag*w[2],order)&&dot(w,slope)%p==0&&dot(board[i],slope)%p){
          pass=false;break;
        }
      if(pass)return true;
    }
    return false;
  }
  auto transverse(const Board& board,int m)const{
    std::vector<std::pair<Mark,int>> tests;
    for(auto line:lines)for(int j=0;j<3;j++){
      int i=line[j],u=line[(j+1)%3],v=line[(j+2)%3];
      auto [a,b,r]=board[i];
      int g=std::gcd(a,b);
      V w={a/g,b/g},sum={board[u][0]+board[v][0],board[u][1]+board[v][1]};
      if(det(w,sum)||!minor(board[i],board[u]))continue;
      int k=w[0]?sum[0]/w[0]:sum[1]/w[1];
      if(k%p==0)continue;
      for(int t=0;t<m;t++)if(mod(g*t-r,m)==0&&mod(k*t-board[u][2]-board[v][2],m)==0)
        tests.push_back({{w[0],w[1],t},u});
    }
    return tests;
  }
  bool feasible(const Board& board,int m,bool small_two_cubic)const{
    const auto tests=transverse(board,m);
    Search rules(1,m,1,true,true,true);
    bool chord=rules.chord_twist(board);
    if(chord&&m!=1)return false;
    std::array<int,9> images{};
    if(m==1&&leading(board,images,1,tests,0,0,0))return true;
    if(!chord)for(int order:{2,3}){
      if(m!=1&&m!=order)continue;
      int tag=m==1?0:1;
      for(int a=0;a<order;a++)for(int b=0;b<order;b++){
        if(m==1&&!a&&!b)continue;
        for(int i=0;i<9;i++)images[i]=mod(dot(board[i],{a,b})+tag*board[i][2],order);
        if(!leading(board,images,order,tests,a,b,tag))continue;
        if(order==3&&!flex_five_at(board,images))continue;
        if(m!=1||(order==2&&small_two_cubic)){
          std::array<V,9> pts;
          for(int i=0;i<9;i++)pts[i]=square_exact[images[i]*(6/order)];
          if(!exact_jet(board,pts,p))continue;
        }
        return true;
      }
    }
    int tag=m==1?0:n/m;
    for(const LiftModel* model:{&square,&nonsquare}){
      if((m==3&&model==&nonsquare)||(chord&&model==&square))continue;
      for(int a=0;a<n;a++)for(int b=0;b<n;b++){
        int g=std::gcd(n,std::gcd(tag,std::gcd(a,b)));
        int order=n/g;
        if(order<=2||(order==3&&model==&square))continue;
        for(int i=0;i<9;i++)images[i]=mod(dot(board[i],{a,b})+tag*board[i][2],n);
        bool pass=true;
        for(auto [w,i]:tests)if(!mod(dot(w,{a,b})+tag*w[2],n)&&images[i]){
          pass=false;break;
        }
        if(!pass)continue;
        A first{},second{};
        for(auto l:lines){
          auto [i,j,k]=l;
          auto &packet=model->table[(images[i]*n+images[j])*n+images[k]];
          if(packet.residual<0){pass=false;break;}
          A row={0,0,packet.residual};
          for(int h=0;h<3;h++)for(int u=0;u<2;u++)row[u]+=packet.coefficients[h]*board[l[h]][u];
          for(auto &v:row)v=mod(v,p);
          if(row[0]){
            if(!first[0]){first=row;continue;}
            int q=row[0];
            for(int u=0;u<3;u++)row[u]=mod(row[u]*first[0]-first[u]*q,p);
          }
          if(row[1]){
            if(!second[1]){second=row;continue;}
            row[2]=mod(row[2]*second[1]-second[2]*row[1],p);
          }
          if(row[2]){pass=false;break;}
        }
        if(!pass)continue;
        if(order==3){
          std::array<int,9> indices;
          for(int i=0;i<9;i++)indices[i]=images[i]/g;
          if(!leading(board,indices,3,{},0,0,-1))continue;
        }
        if(model==&square){
          std::array<int,9> flex{};
          for(int i=0;i<9;i++){
            V e=model->centres[images[i]];
            if(e[0]==0)flex[i]=e[1]>0?1:2;
          }
          if((m!=1||p==5)&&!flex_five_at(board,flex))continue;
          if((!a||model->centres[a]!=infinity)&&(!b||model->centres[b]!=infinity)
              &&(!tag||model->centres[tag]!=infinity)){
            std::array<V,9> pts;
            for(int i=0;i<9;i++)pts[i]=model->centres[images[i]];
            if(!exact_jet(board,pts,p))continue;
          }
        }
        return true;
      }
    }
    return false;
  }
  bool flex_five_at(const Board& board,const std::array<int,9>& readings)const{
    for(auto l:lines){
      int a=readings[l[0]],b=readings[l[1]],c=readings[l[2]];
      if(!a||!b||!c||(a==b&&b==c))continue;
      int lone=a==b?l[2]:a==c?l[1]:l[0];
      for(int i:l)if(i!=lone&&!minor(board[i],board[lone])){
        int s=std::gcd(board[i][0],board[i][1]),t=std::gcd(board[lone][0],board[lone][1]);
        while(s%p==0&&t%p==0){s/=p;t/=p;}
        if(s%p&&t%p)return false;
      }
    }
    return true;
  }
};

int main(int argc,char** argv){
  if(argc<3)return 1;
  int m=std::atoi(argv[1]);
  std::vector<LiftPrime> primes;
  bool real=false,small_two_cubic=false;
  for(int i=2;i<argc;i++){
    if(std::string(argv[i])=="--real")real=true;
    else if(std::string(argv[i])=="--small-two-cubic")small_two_cubic=true;
    else primes.emplace_back(std::atoi(argv[i]));
  }
  std::vector<std::size_t> counts(primes.size()+2);
  std::string line;
  while(std::getline(std::cin,line)){
    if(line.empty()||line[0]!='(')continue;
    auto read=line;
    for(auto& c:read)if(c=='('||c==')'||c==',')c=' ';
    std::istringstream input(read);
    Board board{};
    for(auto& z:board){
      input>>z[0]>>z[1];
      if(m>1)input>>z[2];
      assert(input);
    }
    counts[0]++;
    std::size_t i=0;
    while(i<primes.size()&&primes[i].feasible(board,m,small_two_cubic))counts[++i]++;
    if(i==primes.size()&&(!real||RealTest(board,m).feasible())){
      counts.back()++;
      std::cout<<line<<'\n';
    }
  }
  std::cerr<<"input "<<counts[0];
  for(std::size_t i=0;i<primes.size();i++)std::cerr<<" after "<<primes[i].p<<" "<<counts[i+1];
  if(real)std::cerr<<" after real "<<counts.back();
  std::cerr<<'\n';
}
