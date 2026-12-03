// Part III: finite reduction certificates at 5 and 11.
#define main part2_local_screen
#include "local_screen.cpp"
#undef main

bool nonflex_three(const B& board,int a,int b,int p){
  std::array<int,9> locations;
  for(int j=0;j<9;j++)locations[j]=mod(a*board[j][0]+b*board[j][1],3);
  for(auto l:lines){
    std::array<int,3> r={locations[l[0]],locations[l[1]],locations[l[2]]};
    std::sort(r.begin(),r.end());
    if(r!=std::array<int,3>{0,0,0}&&r!=std::array<int,3>{0,1,2})return false;
  }
  for(int t=0;t<=p;t++){
    V uv=t==p?V{1,0}:V{t,1};
    bool ok=true;
    for(auto l:lines){
      int nonzero=locations[l[0]]+locations[l[1]]+locations[l[2]];
      int sum=0;
      for(int j:l){
        int v=mod(board[j][0]*uv[0]+board[j][1]*uv[1],p);
        if(!nonzero)sum+=cub(v,p);
        else if(locations[j])sum+=v;
      }
      if(mod(sum,p)){ok=false;break;}
    }
    if(ok)return true;
  }
  return false;
}

bool good_interior(const B& board,const Prime& prime){
  int n=prime.n;
  for(int i=0;i<n;i++)for(int j=0;j<n;j++){
    int scale=std::gcd(n,std::gcd(i,j)), order=n/scale;
    if(order<=2)continue;
    if(order==3){
      if(nonflex_three(board,i/scale,j/scale,prime.p))return true;
      continue;
    }
    std::array<int,9> a;
    for(int k=0;k<9;k++)a[k]=mod(board[k][0]*i+board[k][1]*j,n);
    for(const auto& type:prime.valid){
      bool ok=true;
      for(auto l:lines)if(!type[(a[l[0]]*n+a[l[1]])*n+a[l[2]]]){ok=false;break;}
      if(ok)return true;
    }
  }
  return false;
}

int main(int argc,char** argv){
  int d=std::atoi(argv[1]);
  std::vector<Prime> primes;
  for(int j=2;j<argc;j++)primes.emplace_back(std::atoi(argv[j]));
  std::string line;
  int index=-1;
  while(std::getline(std::cin,line)){
    if(line.empty()||line[0]!='(')continue;
    auto raw=line;
    for(char& c:line)if(c=='('||c==')'||c==',')c=' ';
    std::istringstream read(line);
    B board;
    for(auto& v:board){read>>v[0]>>v[1];assert(read);}
    board=coordinates(board,d);
    ++index;
    bool possible=true;
    std::ostringstream modes;
    for(const auto& prime:primes){
      int p=prime.p;
      bool f=formal(board,p), a=small_reduction(board,p,2),
           b=small_reduction(board,p,3), c=good_interior(board,prime);
      if(!(f||a||b||c)){
        std::cerr<<index<<" rejected "<<p<<'\n';
        possible=false;break;
      }
      modes<<" "<<p<<":"<<f<<a<<b<<c;
    }
    if(possible){
      std::cout<<raw<<'\n';
      std::cerr<<index<<modes.str()<<'\n';
    }
  }
}
