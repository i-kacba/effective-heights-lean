// Rank-two label census in maximal-minor charts, including cyclic torsion.
// Usage: part5_search DELTA TORSION_ORDER [WORD_BOUND] [--no-rect] [--p5]
#define main part5_old_local
#include "local_screen.cpp"
#undef main
#include <bitset>
#include <cstdint>
#include <unordered_map>

using Mark = std::array<int,3>;
using Board = std::array<Mark,9>;
template<int Words>
struct Bits {
  std::array<std::uint64_t,Words> words{};
  constexpr int size()const{return 64*Words;}
  bool operator[](unsigned i)const{return words[i/64]&(std::uint64_t(1)<<(i%64));}
  void set(unsigned i){words[i/64]|=std::uint64_t(1)<<(i%64);}
  bool none()const{return std::all_of(words.begin(),words.end(),[](auto n){return !n;});}
  Bits& operator&=(const Bits& other){
    for(int k=0;k<Words;k++)words[k]&=other.words[k];
    return *this;
  }
  Bits& operator|=(const Bits& other){
    for(int k=0;k<Words;k++)words[k]|=other.words[k];
    return *this;
  }
  template<class Use>
  void each(Use use)const{
    for(int k=0;k<Words;k++)for(auto b=words[k];b;b&=b-1)
      use(64*k+__builtin_ctzll(b));
  }
};
using Mask=Bits<8>;
using Domain=Bits<4>;
using Signs = std::uint64_t;
struct Model {int a,b,tag,order,type,s,t;};

bool same_packet(int i,int j){return i/3==j/3 || i%3==j%3;}
V freepart(Mark z){return {z[0],z[1]};}
int minor(Mark u,Mark v){return det(freepart(u),freepart(v));}
int at(int i,int j){return 3*mod(2*(i+j),3)+mod(2*(i-j),3);}
const auto rectangles=[]{
  std::array<std::array<int,4>,9> out{};
  int n=0;
  for(int a=0;a<3;a++)for(int b=a+1;b<3;b++)
    for(int c=0;c<3;c++)for(int d=c+1;d<3;d++)
      out[n++]={at(a,c),at(b,d),at(a,d),at(b,c)};
  return out;
}();

struct SignsTable{
  std::array<Signs,9> positive{};
  Signs all=0,full=0;
  Signs single(int i,int j,int k)const {
    return positive[i]&~(positive[j]|positive[k]);
  }
  SignsTable(){
    std::array<bool,512> allowed{};
    allowed[0]=true;
    for(int axis=0;axis<2;axis++)for(int a=0;a<3;a++){
      unsigned row=0;
      for(int i=0;i<3;i++)row|=1u<<(axis?at(a,i):at(i,a));
      for(unsigned mask=row;mask;mask=(mask-1)&row)allowed[mask]=true;
    }
    int k=0;
    for(int mask=0;mask<512;mask++)if(allowed[mask]){
      Signs bit=Signs(1)<<k++;
      all|=bit;
      if(std::bitset<9>(mask).count()==3)full|=bit;
      for(int i=0;i<9;i++)if(mask&(1u<<i))positive[i]|=bit;
    }
    assert(k==34);
  }
};
const SignsTable signs;

struct Local {
  // Types 0,1 are good interior images. Types 2,3 are order-two and
  // flex images, type 4 is formal, and type 5 is good nonflex C3.
  Prime prime;
  int L;
  std::vector<Model> models;
  std::vector<std::vector<std::pair<int,int>>> values;
  std::unordered_map<unsigned,Mask> cache;
  Mask all;
  struct Completion {
    int size;
    std::vector<int> codes;
    std::vector<Domain> pair;
  };
  std::vector<Completion> completions;

  Local(int p,int m,const std::vector<Mark>& labels):prime(p),L(labels.size()){
    int n=p+1;
    auto slopes=[&](int a,int b,int tag,int order,int type){
      for(int t=0;t<=p;t++)models.push_back({a,b,tag,order,type,t==p?1:t,t==p?0:1});
    };
    if(m==1)slopes(0,0,0,1,4);
    if(m!=3)
      for(int a=0;a<2;a++)for(int b=0;b<2;b++)
        if(m==2||a||b)slopes(a,b,m==2,2,2);
    if(m!=2)
      for(int a=0;a<3;a++)for(int b=0;b<3;b++)
        if(m==3||a||b)slopes(a,b,m==3,3,3);
    for(int type=0;type<(m==3?1:2);type++)
      for(int a=0;a<n;a++)for(int b=0;b<n;b++){
        int tag=m==1?0:n/m;
        int divisor=std::gcd(std::gcd(n,tag),std::gcd(a,b));
        int order=n/divisor;
        if(order<=2||(order==3&&type==0))continue;
        if(order==3){slopes(a/divisor,b/divisor,0,3,5);continue;}
        models.push_back({a,b,tag,n,type,0,0});
      }
    assert(models.size()<=all.size());
    values.reserve(models.size());
    for(unsigned i=0;i<models.size();i++){
      all.set(i);
      auto z=models[i];
      std::vector<std::pair<int,int>> row;
      for(auto v:labels)row.push_back({
        mod(v[0]*z.a+v[1]*z.b+v[2]*z.tag,z.order),
        mod(v[0]*z.s+v[1]*z.t,p)});
      values.push_back(std::move(row));
    }
  }

  bool permits(unsigned i,int a,int b,int c)const{
    auto g=models[i];
    auto [u,x]=values[i][a];auto [v,y]=values[i][b];auto [w,z]=values[i][c];
    int p=prime.p;
    if(g.type<=1)return prime.valid[g.type][(u*g.order+v)*g.order+w];
    if(!u&&!v&&!w)return (cub(x,p)+cub(y,p)+cub(z,p))%p==0;
    if((u!=0)+(v!=0)+(w!=0)==2)
      return (u+v+w)==g.order&&((u?x:0)+(v?y:0)+(w?z:0))%p==0;
    if(g.type==3&&u&&v&&w&&(u+v+w==4||u+v+w==5)){
      int lone=u+v+w==4?2:1;
      return (u==lone?x:v==lone?y:z)==0;
    }
    return false;
  }

  void prepare_completions(){
    assert(L<=Domain{}.size());
    for(unsigned i=0;i<models.size();i++){
      const auto& g=models[i];
      int stride=g.type<=1?1:prime.p;
      int size=g.order*stride;
      Completion data{size,{},std::vector<Domain>(size*size)};
      std::vector<Domain> bins(size);
      std::vector<int> example(size,-1);
      for(int j=0;j<L;j++){
        auto [a,b]=values[i][j];
        int c=a*stride+b;
        data.codes.push_back(c);
        bins[c].set(j);
        example[c]=j;
      }
      for(int a=0;a<size;a++)if(example[a]>=0)
        for(int b=0;b<=a;b++)if(example[b]>=0){
          auto& out=data.pair[a*size+b];
          for(int c=0;c<size;c++)
            if(example[c]>=0&&permits(i,example[a],example[b],example[c]))out|=bins[c];
          data.pair[b*size+a]=out;
        }
      completions.push_back(std::move(data));
    }
  }

  Domain complete_pair(int a,int b,const Mask& possible)const{
    Domain out;
    possible.each([&](int i){
      const auto& d=completions[i];
      out|=d.pair[d.codes[a]*d.size+d.codes[b]];
    });
    return out;
  }

  const Mask& get(int a,int b,int c){
    A ids={a,b,c};
    std::sort(ids.begin(),ids.end());
    unsigned key=(ids[0]*L+ids[1])*L+ids[2];
    auto [it,inserted]=cache.try_emplace(key);
    if(!inserted)return it->second;
    Mask& result=it->second;
    for(unsigned i=0;i<models.size();i++){
      if(permits(i,a,b,c))result.set(i);
    }
    return result;
  }
};

#include "part5_lift5.hpp"

const auto symmetries=[]{
  std::vector<std::array<int,9>> result;
  A r={0,1,2};
  do{
    A c={0,1,2};
    do{
      for(bool transpose:{false,true}){
        std::array<int,9> p;
        for(int i=0;i<3;i++)for(int j=0;j<3;j++)
          p[3*i+j]=transpose?3*c[j]+r[i]:3*r[i]+c[j];
        result.push_back(p);
      }
    }while(std::next_permutation(c.begin(),c.end()));
  }while(std::next_permutation(r.begin(),r.end()));
  return result;
}();
struct Search{
  int d,m,bound,L,pivot_slot;
  bool use_rectangles,use_lift,deduplicate;
  bool allow_repeats=true;
  bool flex_descent=false;
  bool prefix_domains=false;
  std::vector<Mark> labels;
  std::vector<Local> local;
  std::vector<std::vector<int>> compat;
  std::vector<Domain> compat_domains;
  std::vector<int> minors;
  std::vector<std::vector<Signs>> links;
  std::array<int,9> id{};
  std::array<bool,9> used{};
  std::array<int,6> kind{};
  std::array<unsigned long long,10> nodes{};
  std::array<unsigned long long,2> local_rejected{};
  unsigned long long rectangles_rejected=0,accepted=0;
  unsigned long long lifted_rejected=0,duplicates=0;

  Search(int delta,int m0,int word,bool rect,bool lift,bool unique)
    :d(delta),m(m0),bound(word),use_rectangles(rect),use_lift(lift),deduplicate(unique){}

  void setup(int h,int b,int k,bool p5){
    labels.clear();local.clear();compat.clear();links.clear();minors.clear();
    for(int x=-d;x<=d;x++)for(int y=-d;y<=d;y++)if((x||y)&&y%k==0&&(x-b*(y/k))%h==0)
      for(int t=0;t<m;t++)labels.push_back({(x-b*(y/k))/h,y/k,t});
    L=labels.size();compat.resize(L);minors.resize(L*L);
    for(int i=0;i<L;i++)for(int j=0;j<L;j++){
      int n=minor(labels[i],labels[j]);
      minors[i*L+j]=n;
      if(std::abs(n)<=d)compat[i].push_back(j);
    }
    // Compress the per-slot sign constraints for identical or opposite
    // free labels. Distinct signed directions need no such comparison.
    links.assign(81,std::vector<Signs>(L*m*2,signs.all));
    for(int i=0;i<9;i++)for(int j=0;j<9;j++)if(i!=j)
      for(int a=0;a<L;a++)for(int flip:{0,1})for(int t=0;t<m;t++){
        int u=labels[a][2];
        int shift=mod(t+(flip?u:-u),m);
        Signs p=signs.positive[i],q=signs.positive[j];
        if(flip)p=~p;
        Signs result=0;
        if(!shift) {
          if(!flip&&same_packet(i,j))result=signs.all&~(p|q);
        }else if(m==2)result=p^q;
        else result=shift==1?(~p&q):(p&~q);
        links[9*i+j][(2*a+flip)*m+t]=result;
      }
    local.emplace_back(5,m,labels);
    if(!p5)local.emplace_back(11,m,labels);
    if(prefix_domains&&L<=Domain{}.size()){
      compat_domains.assign(L,{});
      for(int i=0;i<L;i++)for(int j:compat[i])compat_domains[i].set(j);
      for(auto& p:local)p.prepare_completions();
    }else compat_domains.clear();
  }

  bool rank_packet(int k,Signs& mask){
    auto l=lines[k];
    if(!used[l[0]]||!used[l[1]]||!used[l[2]])return true;
    int a=id[l[0]],b=id[l[1]],c=id[l[2]];
    A w={minors[b*L+c],minors[c*L+a],minors[a*L+b]};
    int g=std::gcd(w[0],std::gcd(w[1],w[2]));
    bool repeated=a==b||b==c||a==c;
    if(!g)return repeated;
    for(int& t:w)t/=g;
    int norm=std::max({std::abs(w[0]),std::abs(w[1]),std::abs(w[2])});
    if(norm>bound)return false;
    if(norm>2||repeated||mod(w[0]*labels[a][2]+w[1]*labels[b][2]+w[2]*labels[c][2],m))return true;
    A left=w,right={-w[0],-w[1],-w[2]};
    std::sort(left.begin(),left.end());std::sort(right.begin(),right.end());
    A s=std::min(left,right);
    if(s==A{-1,-1,1}||s==A{-2,1,1}){
      int type=s==A{-1,-1,1}?1:2;
      if(type==1&&m==3)return false;
      int seen=0;
      for(int j=0;j<6;j++)if(j!=k&&kind[j]){
        if(kind[j]!=type||(j<3)!=(k<3))return false;
        seen++;
      }
      if(seen>=2)return false;
      kind[k]=type;
      for(int i=0;i<3;i++)
        if(w[i]*w[(i+1)%3]<0&&w[i]*w[(i+2)%3]<0)
          mask&=signs.single(l[i],l[(i+1)%3],l[(i+2)%3]);
      if(type==2)mask&=signs.full;
      return bool(mask);
    }
    return s==A{-2,0,1}||s==A{-2,-2,1}||s==A{-2,-1,2}||s==A{-2,-2,-1}||s==A{-1,0,1};
  }

  bool violates_rectangle(int slot){
    for(auto r:rectangles){
      if(std::find(r.begin(),r.end(),slot)==r.end())continue;
      if(std::any_of(r.begin(),r.end(),[&](int i){return !used[i];}))continue;
      auto a=labels[id[r[0]]],b=labels[id[r[1]]],c=labels[id[r[2]]],e=labels[id[r[3]]];
      if(a[0]+b[0]==c[0]+e[0]&&a[1]+b[1]==c[1]+e[1]&&mod(a[2]+b[2]-c[2]-e[2],m)==0)
        return true;
    }
    return false;
  }

  std::vector<std::pair<Mark,int>> transverse(const Board& board){
    std::vector<std::pair<Mark,int>> tests;
    for(auto line:lines)for(int j=0;j<3;j++){
      int i=line[j],u=line[(j+1)%3],v=line[(j+2)%3];
      Mark r=board[i],p=board[u],q=board[v];
      int g=std::gcd(r[0],r[1]);
      V w={r[0]/g,r[1]/g},sum={p[0]+q[0],p[1]+q[1]};
      if(det(w,sum)||!det(w,freepart(p)))continue;
      int k=w[0]?sum[0]/w[0]:sum[1]/w[1];
      if(k%5==0)continue;
      for(int t=0;t<m;t++)if(mod(g*t-r[2],m)==0&&mod(k*t-p[2]-q[2],m)==0)
        tests.push_back({{w[0],w[1],t},u});
    }
    return tests;
  }

  bool chord_twist(const Board& b){
    for(int k=0;k<6;k++){
      auto line=lines[k];
      for(int j=0;j<3;j++){
        int r=line[j],u=line[(j+1)%3],v=line[(j+2)%3];
        if(b[u]!=b[v])continue;
        int other=k<3?3+r%3:r/3;
        Mark sum=b[u];
        for(int i:lines[other])if(i!=r)
          for(int t=0;t<3;t++)sum[t]+=b[i][t];
        if(sum[0]==0&&sum[1]==0&&mod(sum[2],m)==0)return true;
      }
    }
    return false;
  }

  bool lift(const Board& board,const Mask& candidates){
    auto tests=transverse(board);
    bool chord=chord_twist(board);
    if(chord&&m!=1)return false;
    for(unsigned i=0;i<local[0].models.size();i++)if(candidates[i]){
      auto mode=local[0].models[i];
      if(chord&&(mode.type==0||mode.type==2||mode.type==3))continue;
      bool obstructed=false;
      for(auto [w,j]:tests){
        if(mod(mode.a*w[0]+mode.b*w[1]+mode.tag*w[2],mode.order))continue;
        auto [location,lead]=local[0].values[i][id[j]];
        if(location||(lead&&mod(mode.s*w[0]+mode.t*w[1],5)==0)){
          obstructed=true;break;
        }
      }
      if(obstructed)continue;
      if(mode.type==2||mode.type==4)return true;
      std::array<int,9> images{};
      for(int j=0;j<9;j++)images[j]=local[0].values[i][id[j]].first;
      if(mode.type==3 && flex_five(board,images))return true;
      if(mode.type==5)for(auto& x:images)x*=2;
      if(mode.type!=3&&good_five(board,images,mode.type!=0))return true;
    }
    return false;
  }

  bool canonical(const Board& board){
    if(pivot_slot==4)
      for(int i=0;i<9;i++)for(int j=i+1;j<9;j++)
        if(same_packet(i,j)&&std::abs(minor(board[i],board[j]))==d)return false;
    B base;
    for(int i=0;i<9;i++)base[i]={minor(board[i],board[pivot_slot]),minor(board[0],board[i])};
    for(auto p:symmetries){
      const auto a=board[p[0]],b=board[p[pivot_slot]];
      int D=minor(a,b);
      if(std::abs(D)!=d)continue;
      int sign=D>0?1:-1;
      int direction=0;
      for(int i=0;i<9;i++){
        V q={sign*minor(board[p[i]],b),sign*minor(a,board[p[i]])};
        if(q<base[i]){direction=-1;break;}
        if(q>base[i]){direction=1;break;}
      }
      if(direction<0)return false;
      if(direction>0||m==1)continue;
      for(int s=0;s<m;s++)for(int t=0;t<m;t++)
        for(int i=0;i<9;i++){
          auto q=board[p[i]];
          int tag=mod(q[2]+s*q[0]+t*q[1],m);
          if(tag<board[i][2])return false;
          if(tag>board[i][2])break;
        }
    }
    return true;
  }

  void complete(const Mask& candidates){
    int g=0;
    Board board;
    for(int i=0;i<9;i++){
      board[i]=labels[id[i]];
      for(int j=0;j<i;j++)g=std::gcd(g,minors[id[i]*L+id[j]]);
    }
    if(g!=1)return;
    for(int a=0;a<m;a++)for(int b=0;b<m;b++){
      if(m==1)continue;
      if(std::all_of(board.begin(),board.end(),[&](Mark p){return mod(p[2]+a*p[0]+b*p[1],m)==0;}))
        return;
    }
    if(use_lift&&!lift(board,candidates)){lifted_rejected++;return;}
    if(deduplicate&&!canonical(board)){duplicates++;return;}
    accepted++;
    std::cout<<"(";
    for(int i=0;i<9;i++){
      auto p=board[i];
      std::cout<<(i?", ":"")<<"("<<p[0]<<", "<<p[1];
      if(m>1)std::cout<<", "<<p[2];
      std::cout<<")";
    }
    std::cout<<")\n";
  }

  void visit(int depth,Signs sign,bool repeated,const std::array<Mask,2>& state,
             unsigned descent=511){
    nodes[depth]++;
    if(depth==9){complete(state[0]);return;}
    int s=-1,best=-1,prior=-1;
    for(int i=0;i<9;i++){
      if(used[i]){
        if(prior<0||compat[id[i]].size()<compat[id[prior]].size())prior=i;
        continue;
      }
      int row=0,col=0;
      for(int j:lines[i/3])row+=used[j];
      for(int j:lines[3+i%3])col+=used[j];
      int score=10*((row==2)+(col==2))+row+col;
      if(score>best){s=i;best=score;}
    }
    auto place=[&](int j){
      Mark q=labels[j];
      Signs allowed=sign;
      bool equal=repeated;
      for(int i=0;i<9&&allowed;i++)if(used[i]){
        int a=id[i]; Mark p=labels[a];
        if(std::abs(minors[a*L+j])>d){allowed=0;break;}
        if(prefix_domains&&deduplicate&&pivot_slot==4&&same_packet(i,s)&&std::abs(minors[a*L+j])==d){
          allowed=0;break;
        }
        if(a==j){
          if(equal||!allow_repeats){allowed=0;break;}
          equal=true;
        }
        if(p[0]==q[0]&&p[1]==q[1])allowed&=links[9*i+s][2*a*m+q[2]];
        else if(p[0]==-q[0]&&p[1]==-q[1])allowed&=links[9*i+s][(2*a+1)*m+q[2]];
      }
      if(!allowed)return;
      used[s]=true;id[s]=j;
      if(rank_packet(s/3,allowed)&&rank_packet(3+s%3,allowed)){
        if(use_rectangles&&violates_rectangle(s)){
          rectangles_rejected++;
        }else{
          auto next=state;
          unsigned possible_descent=descent;
          if(flex_descent)for(int k:{s/3,3+s%3}){
            auto [a,b,c]=lines[k];
            if(!used[a]||!used[b]||!used[c])continue;
            Mark sum{};
            for(int i:{a,b,c})for(int j=0;j<3;j++)sum[j]+=labels[id[i]][j];
            for(int a=0;a<3;a++)for(int b=0;b<3;b++)
              if((a*sum[0]+b*sum[1]+sum[2])%3)possible_descent&=~(1u<<(3*a+b));
          }
          if(!possible_descent)allowed=0;
          for(unsigned p=0;p<local.size();p++){
            if(!allowed)break;
            for(int k:{s/3,3+s%3}){
              auto [a,b,c]=lines[k];
              if(used[a]&&used[b]&&used[c])next[p]&=local[p].get(id[a],id[b],id[c]);
            }
            if(next[p].none()){local_rejected[p]++;allowed=0;break;}
          }
          if(allowed)visit(depth+1,allowed,equal,next,possible_descent);
        }
      }
      for(int k:{s/3,3+s%3})
        if(std::all_of(lines[k].begin(),lines[k].end(),[&](int i){return used[i];}))kind[k]=0;
      used[s]=false;
    };
    if(compat_domains.empty()){
      for(int j:compat[id[prior]])place(j);
      return;
    }
    Domain domain=compat_domains[id[prior]];
    for(int i=0;i<9;i++)if(used[i]&&i!=prior)domain&=compat_domains[id[i]];
    for(int k:{s/3,3+s%3}){
      A packet=lines[k];
      int a=-1,b=-1;
      for(int i:packet)if(used[i]){
        if(a<0)a=id[i];
        else b=id[i];
      }
      if(b<0)continue;
      for(unsigned p=0;p<local.size();p++)domain&=local[p].complete_pair(a,b,state[p]);
    }
    domain.each(place);
  }

  void pivot(int slot,V first,V second){
    pivot_slot=slot;
    auto index=[&](V v,int t){
      auto it=std::find(labels.begin(),labels.end(),Mark{v[0],v[1],t});
      assert(it!=labels.end());
      return int(it-labels.begin());
    };
    for(int a=0;a<m;a++)for(int b=0;b<m;b++){
      V pair={a,b};
      bool minimal=true;
      for(int s=0;s<m;s++)for(int t=0;t<m;t++)
        if(V{mod(a+first[0]*s+first[1]*t,m),mod(b+second[0]*s+second[1]*t,m)}<pair)minimal=false;
      if(!minimal)continue;
      id[0]=index(first,a);id[slot]=index(second,b);
      used[0]=used[slot]=true;
      std::array<Mask,2> state;
      for(unsigned p=0;p<local.size();p++)state[p]=local[p].all;
      visit(2,m==3?signs.full:signs.all,false,state);
      used[0]=used[slot]=false;
    }
  }
};

#ifndef PART5_SEARCH_LIBRARY
int main(int argc,char** argv){
  if(argc<3)return 1;
  int d=std::atoi(argv[1]),m=std::atoi(argv[2]),bound=d;
  bool rect=true,p5=false,lift=true,unique=true,calibration=false;
  for(int i=3;i<argc;i++){
    std::string option=argv[i];
    if(option=="--no-rect")rect=false;
    else if(option=="--p5")p5=true;
    else if(option=="--no-lift")lift=false;
    else if(option=="--labelled")unique=false;
    else if(option=="--calibration")calibration=true;
    else bound=std::atoi(argv[i]);
  }
  assert(d>=1&&m>=1&&m<=3);
  Search run(d,m,bound,rect,lift,unique);
  for(int h=1;h<=d;h++)if(d%h==0)for(int b=0;b<h;b++){
    if(calibration && (d!=2||h!=2||b!=1))continue;
    int k=d/h;
    run.setup(h,b,k,p5);
    run.pivot(1,{d/h,0},{-b*(d/k)/h,d/k});
    if(!calibration)run.pivot(4,{d/h,0},{-b*(d/k)/h,d/k});
    std::cout<<std::flush;
    std::cerr<<"chart "<<h<<" "<<b<<" nodes";
    for(auto n:run.nodes)std::cerr<<" "<<n;
    std::cerr<<" rectangle "<<run.rectangles_rejected<<" p5 "<<run.local_rejected[0]
             <<" p11 "<<run.local_rejected[1]<<" lift "<<run.lifted_rejected<<" duplicates "<<run.duplicates<<" emitted "<<run.accepted<<std::endl;
  }
}
#endif
