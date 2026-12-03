// REFEREE COPY of classical/coupled-packets/bounded.cpp (commit d6be1b9) with
// Search::signs_pass replaced by a direct implementation of the stated condition.
// Everything else is unchanged. See reviews/coupled-packets/REVIEW-PART2.md.
// Pivot-conditioned exact enumeration of short torsion-free grids.
// Compile: g++ -O3 -std=c++17 bounded.cpp -o bounded
// Run: ./bounded MAX_DELTA WORD_BOUND [FIRST_DELTA]
#include <algorithm>
#include <array>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <set>
#include <tuple>
#include <vector>
#include <chrono>
using V=std::array<int,2>;
using B=std::array<V,9>;
using A=std::array<int,3>;
static constexpr A lines[6]={{0,1,2},{3,4,5},{6,7,8},{0,3,6},{1,4,7},{2,5,8}};
int det(V a,V b){ return a[0]*b[1]-a[1]*b[0]; }
V neg(V a){return {-a[0],-a[1]};}
int absmax(A a){return std::max({std::abs(a[0]),std::abs(a[1]),std::abs(a[2])});}
int gc(A a){return std::gcd(std::gcd(a[0],a[1]),a[2]);}
int axis(int i,int j){
  int r=i/3,c=i%3,s=j/3,t=j%3;
  if((r+c-s-t+6)%3==0)return 0;
  if((r-c-s+t+6)%3==0)return 1;
  return -1;
}
bool star(int i,int j){return i/3==j/3 || i%3==j%3;}

struct Word {int kind,positive;};
Word packet(V u,V v,V w,int bound){
  A a={det(v,w),det(w,u),det(u,v)};
  int g=gc(a);
  if(!g) return (u==v||u==w||v==w)?Word{0,-1}:Word{-1,-1};
  for(auto& x:a)x/=g;
  if(absmax(a)>bound) return {-1,-1};
  A s=a,t=a;
  for(auto& x:t)x=-x;
  std::sort(s.begin(),s.end());std::sort(t.begin(),t.end());
  s=std::min(s,t);
  if(s==A{-1,-1,1}){
    for(int k=0;k<3;k++)if(a[k]*a[(k+1)%3]<0 && a[k]*a[(k+2)%3]<0)return {1,k};
  }
  if(s==A{-2,1,1}){
    for(int k=0;k<3;k++)if(std::abs(a[k])==2)return {2,k};
  }
  if(absmax(s)<=2 && s!=A{-2,0,1} && s!=A{-2,-2,1}
                && s!=A{-2,-1,2} && s!=A{-2,-2,-1} && s!=A{-1,0,1})
    return {-1,-1};
  return {0,-1};
}

B canonical(const B& b,int d){
  B best={};bool exists=false;
  for(auto u:b)for(auto v:b){
    int m=det(u,v);
    if(std::abs(m)!=d*d)continue;
    B c;
    for(int i=0;i<9;i++) c[i]={det(b[i],v)*d/m,det(u,b[i])*d/m};
    A r={0,1,2};
    do {
      A s={0,1,2};
      do{
        for(int t=0;t<2;t++){
          B c1;
          for(int i=0;i<3;i++)for(int j=0;j<3;j++)
            c1[3*i+j]= c[t?3*s[j]+r[i]:3*r[i]+s[j]];
          if(!exists||c1<best){best=c1;exists=true;}
        }
      }while(std::next_permutation(s.begin(),s.end()));
    }while(std::next_permutation(r.begin(),r.end()));
  }
  return best;
}

struct Search{
  int d,bound,N;
  std::vector<V> points;
  std::vector<std::vector<int>> compat;
  B board{};
  std::array<int,9> id;
  std::array<bool,9> set{};
  std::array<int,6> kind{},pos{};
  std::vector<std::pair<int,int>> eq,opp;
  std::set<B>& orbits;
  std::size_t visits=0, terminals=0;
  Search(int delta,int h,int b,int k,int word,std::set<B>& ret):d(delta),bound(word),orbits(ret){
    for(int x=-d;x<=d;x++)for(int y=-d;y<=d;y++)
      if((x||y)&&y%k==0&&(x-b*(y/k))%h==0)points.push_back({x,y});
    N=points.size();kind.fill(-1);pos.fill(-1);
    compat.resize(N);
    for(int i=0;i<N;i++)for(int j=0;j<N;j++)
      if(std::abs(det(points[i],points[j]))<=d*d)compat[i].push_back(j);
  }
  int number(V v){
    return std::lower_bound(points.begin(),points.end(),v)-points.begin();
  }
  bool complete(int s,int j,Word& w,int k){
    auto l=lines[k];
    if(l[0]!=s && l[1]!=s && l[2]!=s)return true;
    if((set[l[0]]+(l[0]==s))+(set[l[1]]+(l[1]==s))+(set[l[2]]+(l[2]==s))!=3)return true;
    w=packet(l[0]==s?points[j]:board[l[0]],
             l[1]==s?points[j]:board[l[1]],
             l[2]==s?points[j]:board[l[2]],bound);
    if(w.kind<0)return false;
    if(w.positive>=0)w.positive=l[w.positive];
    return true;
  }
  bool ready(int s,int j,std::array<Word,6>& words){
    for(int k=0;k<6;k++)words[k]={-1,-1};
    if(!complete(s,j,words[s/3],s/3) || !complete(s,j,words[3+s%3],3+s%3)) return false;
    int a=0,c=0;bool ar=false,ac=false,cr=false,cc=false;
    for(int k=0;k<6;k++){
      int tag=words[k].kind>=0?words[k].kind:kind[k];
      if(tag==1){a++; if(k<3)ar=true;else ac=true;}
      if(tag==2){c++; if(k<3)cr=true;else cc=true;}
    }
    if((a&&c)||a>2||c>2||(ar&&ac)||(cr&&cc))return false;
    for(int k=0;k<6;k++){
      int i=words[k].positive>=0?words[k].positive:pos[k];
      if(i<0)continue;
      for(int l=k+1;l<6;l++){
        int j=words[l].positive>=0?words[l].positive:pos[l];
        if(j>=0&&i!=j&&star(i,j))return false;
      }
    }
    return true;
  }
  bool pair_ok(int s,int j){
    int e=eq.size();
    unsigned axes=0;
    for(auto [i,k]:opp) axes|=1u<<axis(i,k);
    V v=points[j];
    for(int i=0;i<9;i++)if(set[i]){
      if(std::abs(det(v,board[i]))>d*d)return false;
      if(v==board[i]&&(!star(i,s)||++e>1))return false;
      if(v==neg(board[i])){
        if(star(i,s))return false;
        int ax=axis(i,s);
        if(ax<0||(axes&(1u<<ax)))return false;
        axes|=1u<<ax;
      }
    }
    return true;
  }
  bool signs_pass(){
    // REFEREE FIX: orderings of the ADDITIVE rows and columns themselves.
    // Cell (pr,pc) has additive coordinates (pr+pc, pr-pc) mod 3; additive (a,b)
    // is the packet cell (2(a+b), 2(a-b)) mod 3. For each ordering ro of additive
    // rows and co of additive columns: opposite pairs on the smallest row/column,
    // and S a prefix of the first additive row or first additive column (the
    // only lower ideals of size <= 3 meeting each packet at most once).
    int nA=std::count(kind.begin(),kind.end(),1);
    int nC=std::count(kind.begin(),kind.end(),2);
    auto cell=[](int a,int b){int pr=(2*(a+b))%3,pc=((2*(a-b))%3+3)%3;return 3*pr+pc;};
    A ro={0,1,2};
    do{
      A co={0,1,2};
      do{
        bool ok=true;
        for(auto [i,j]:opp){
          int a=(i/3+i%3)%3,b=(i/3-i%3+3)%3;
          if(axis(i,j)==0?a!=ro[0]:b!=co[0]){ok=false;break;}
        }
        if(!ok)continue;
        for(int z=0;z<7;z++){
          const int sizes[7]={0,1,2,3,1,2,3};
          int n=sizes[z];
          if(nC&&n!=3)continue;
          if(nA&&n==0)continue;
          unsigned mask=0;
          for(int j=0;j<n;j++)mask|=1u<<(z<4?cell(ro[0],co[j]):cell(ro[j],co[0]));
          ok=true;
          for(auto [i,j]:opp)if(((mask>>i)&1)==((mask>>j)&1)){ok=false;break;}
          if(!ok)continue;
          for(auto [i,j]:eq)if(((mask>>i)&1)!=((mask>>j)&1)){ok=false;break;}
          if(!ok)continue;
          for(int k=0;k<6;k++)if(pos[k]>=0){
            for(int j:lines[k])if(bool(mask&(1u<<j))!=(j==pos[k])){ok=false;break;}
          }
          if(ok)return true;
        }
      }while(std::next_permutation(co.begin(),co.end()));
    }while(std::next_permutation(ro.begin(),ro.end()));
    return false;
  }
  void run(int depth){
    visits++;
    if(depth==9){
      int g=0;
      for(int i=0;i<9;i++)for(int j=0;j<i;j++)g=std::gcd(g,det(board[i],board[j]));
      if(g!=d||!signs_pass())return;
      terminals++;orbits.insert(canonical(board,d));return;
    }
    int s=-1,best=-1;
    for(int i=0;i<9;i++)if(!set[i]){
      int row=0,col=0;
      for(int k:lines[i/3])row+=set[k];
      for(int k:lines[3+i%3])col+=set[k];
      int score=10*((row==2)+(col==2))+row+col;
      if(score>best){s=i;best=score;}
    }
    int prior=0;
    for(int i=1;i<9;i++)if(set[i]&&compat[id[i]].size()<compat[id[prior]].size())prior=i;
    for(int j:compat[id[prior]]){
      if(!pair_ok(s,j))continue;
      std::array<Word,6> words;
      if(!ready(s,j,words))continue;
      int e0=eq.size(),o0=opp.size();
      for(int i=0;i<9;i++)if(set[i]){
        if(points[j]==board[i])eq.push_back({i,s});
        if(points[j]==neg(board[i]))opp.push_back({i,s});
      }
      board[s]=points[j];id[s]=j;set[s]=true;
      for(int k:{s/3,3+s%3})if(words[k].kind>=0){kind[k]=words[k].kind;pos[k]=words[k].positive;}
      run(depth+1);
      for(int k:{s/3,3+s%3})if(words[k].kind>=0){kind[k]=-1;pos[k]=-1;}
      set[s]=false;eq.resize(e0);opp.resize(o0);
    }
  }
  void pivot(int j){
    board[0]={d,0};board[j]={0,d};
    id[0]=number(board[0]);id[j]=number(board[j]);
    set[0]=set[j]=true;
    run(2);
    set[0]=set[j]=false;
  }
};

int main(int argc,char** argv){
  int hi=argc>1?std::atoi(argv[1]):3,word=argc>2?std::atoi(argv[2]):2,lo=argc>3?std::atoi(argv[3]):1;
  for(int d=lo;d<=hi;d++){
    auto start=std::chrono::steady_clock::now();
    std::set<B> orbits;
    std::size_t visits=0,terminals=0;
    for(int h=1;h<=d;h++)if(d%h==0)for(int b=0;b<h;b++){
      Search s(d,h,b,d/h,word,orbits);
      s.pivot(1);s.pivot(4);
      visits+=s.visits;terminals+=s.terminals;
    }
    double sec=std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count();
    std::cout<<"delta "<<d<<" words "<<word<<" nodes "<<visits<<" terminals "<<terminals
             <<" orbits "<<orbits.size()<<" seconds "<<sec<<std::endl;
    for(const B& bb:orbits){
      std::cout<<"(";
      for(int i=0;i<9;i++)std::cout<<(i?", ":"")<<"("<<bb[i][0]<<", "<<bb[i][1]<<")";
      std::cout<<")\n";
    }
    std::cout<<"done "<<d<<std::endl;
  }
}
