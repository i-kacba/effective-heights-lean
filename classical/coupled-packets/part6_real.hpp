// Strict real-log polygons using integer homogeneous coordinates.
#include <limits>

using Vertex=std::array<long long,3>;
using Polygon=std::vector<Vertex>;

long long evaluate(Vertex pt,Vertex line){
  return pt[0]*line[0]+pt[1]*line[1]+pt[2]*line[2];
}

Polygon clip_exact(const Polygon& old,Vertex line){
  std::vector<long long> val;
  for(auto pt:old)val.push_back(evaluate(pt,line));
  auto [lo,hi]=std::minmax_element(val.begin(),val.end());
  if(*hi<=0)return {};
  if(*lo>=0)return old;
  Polygon next;
  for(std::size_t i=0,j=old.size()-1;i<old.size();j=i++){
    long long u=val[j],v=val[i];
    if((u>0&&v<0)||(u<0&&v>0)){
      Vertex pt;
      for(int k=0;k<3;k++)pt[k]=u*old[i][k]-v*old[j][k];
      long long g=std::gcd(pt[0],std::gcd(pt[1],pt[2]));
      assert(g>0&&pt[2]);
      if(pt[2]<0)g=-g;
      for(auto& c:pt)c/=g;
      next.push_back(pt);
    }
    if(v>=0)next.push_back(old[i]);
  }
  return next;
}

struct RealTemplate {
  int mask;
  std::vector<A> comparisons;
};
const auto real_templates=[]{
  std::vector<RealTemplate> all;
  A r={0,1,2};
  do{
    A c={0,1,2};
    do{
      std::array<V,9> positions;
      for(int i=0;i<9;i++){
        int a=(i/3+i%3)%3,b=mod(i/3-i%3,3);
        positions[i]={r[a],c[b]};
      }
      for(int mask=0;mask<512;mask++){
        auto pos=[&](int i){return (mask>>i)&1;};
        bool ok=true;
        for(auto l:lines)if(pos(l[0])+pos(l[1])+pos(l[2])>1)ok=false;
        if(!ok)continue;
        RealTemplate data{mask,{}};
        for(int i=0;i<9;i++)for(int j=0;j<9;j++){
          auto [a,b]=positions[i];
          auto [u,v]=positions[j];
          if(pos(i)&&!pos(j)&&u<=a&&v<=b)ok=false;
          if(pos(i)==pos(j)&&((a==u&&b<v)||(b==v&&a<u)))data.comparisons.push_back({i,j,-1});
          if(pos(i)&&!pos(j)&&same_packet(i,j))data.comparisons.push_back({i,j,1});
        }
        if(ok)all.push_back(std::move(data));
      }
    }while(std::next_permutation(c.begin(),c.end()));
  }while(std::next_permutation(r.begin(),r.end()));
  return all;
}();

long long floor_ratio(long long a,long long b){
  return a/b-(a%b<0);
}

struct RealTest {
  const Board& board;
  int m;
  int scale;
  std::array<int,9> chosen,rank,offsets{};
  std::array<std::vector<A>,9> constraints;
  RealTest(const Board& board,int m):board(board),m(m),scale(6*m){
    std::iota(chosen.begin(),chosen.end(),0);
    std::stable_sort(chosen.begin(),chosen.end(),[&](int i,int j){
      return std::abs(board[i][0])+std::abs(board[i][1])<std::abs(board[j][0])+std::abs(board[j][1]);
    });
    for(int i=0;i<9;i++)rank[chosen[i]]=i;
  }

  bool visit(int depth,int limit,int mask,const Polygon& polygon){
    if(depth==9)return true;
    int i=chosen[depth];
    auto [a,b,t]=board[i];
    int lo=(mask>>i)&1?0:-limit,hi=lo+limit;
    long long first=std::numeric_limits<long long>::max();
    long long last=std::numeric_limits<long long>::min();
    for(auto pt:polygon){
      long long v=evaluate(pt,{a,b,6*t});
      first=std::min(first,floor_ratio(v-hi*pt[2],scale*pt[2])+1);
      last=std::max(last,-floor_ratio(-v+lo*pt[2],scale*pt[2])-1);
    }
    for(int z=first;z<=last;z++){
      int f=z*scale-6*t;
      Polygon keep=clip_exact(polygon,{a,b,-f-lo});
      if(keep.empty())continue;
      keep=clip_exact(keep,{-a,-b,f+hi});
      if(keep.empty())continue;
      offsets[i]=f;
      for(auto [u,v,s]:constraints[depth]){
        keep=clip_exact(keep,{board[v][0]+s*board[u][0],board[v][1]+s*board[u][1],-offsets[v]-s*offsets[u]});
        if(keep.empty())break;
      }
      if(!keep.empty()&&visit(depth+1,limit,mask,keep))return true;
    }
    return false;
  }

  bool feasible(){
    int sign=m==3?2:3;
    int positive=0,negative=0;
    for(auto l:lines){
      Mark a=board[l[0]],b=board[l[1]],c=board[l[2]];
      if(m!=1&&(a==b||b==c||a==c))continue;
      A w={minor(b,c),minor(c,a),minor(a,b)};
      int g=std::gcd(w[0],std::gcd(w[1],w[2]));
      if(!g)continue;
      for(auto& x:w)x/=g;
      if(mod(w[0]*a[2]+w[1]*b[2]+w[2]*c[2],m))continue;
      A u=w,v={-w[0],-w[1],-w[2]};
      std::sort(u.begin(),u.end());std::sort(v.begin(),v.end());
      auto shape=std::min(u,v);
      if(shape==A{-1,-1,1})sign&=1;
      else if(shape==A{-2,1,1})sign&=2;
      else continue;
      for(int j=0;j<3;j++)
        if(w[j]*w[(j+1)%3]<0&&w[j]*w[(j+2)%3]<0)positive|=1<<l[j];
        else negative|=1<<l[j];
    }
    if(!sign||(positive&negative))return false;
    long long cap=3*m;
    const Polygon box={{-cap,-cap,1},{cap,-cap,1},{cap,cap,1},{-cap,cap,1}};
    for(const auto& item:real_templates){
      int mask=item.mask;
      if((positive&~mask)||(negative&mask))continue;
      bool pass=true;
      for(int i=0;i<9&&pass;i++)for(int j=0;j<i;j++){
        auto [a,b,t]=board[i];auto [u,v,s]=board[j];
        // Inputs have already passed the exact no-opposites predicate.
        bool equal=((mask>>i)^(mask>>j))%2==0;
        if(a==u&&b==v&&((t!=s&&equal)||(t==s&&!equal)
                         ||(m!=1&&t==s&&((mask>>i)&1)))){pass=false;break;}
      }
      if(!pass)continue;
      for(auto& rows:constraints)rows.clear();
      for(auto q:item.comparisons)constraints[std::max(rank[q[0]],rank[q[1]])].push_back(q);
      if((sign&1)&&visit(0,3*m,mask,box))return true;
      if((sign&2)&&std::bitset<9>(mask).count()==3&&visit(0,2*m,mask,box))return true;
    }
    return false;
  }
};
