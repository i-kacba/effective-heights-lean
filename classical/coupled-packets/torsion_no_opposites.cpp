// Part III torsion enumeration. Keep torsion_small.cpp as the Part II replay.
#define COUPLED_CHECK_SIGN_SCREEN
#include "torsion_small.cpp"
#include <cstdint>

namespace {
using Signs = std::uint64_t;
using TBoard = std::array<std::array<int,3>,9>;

const std::vector<std::array<int,9>> symmetries=[]{
  std::vector<std::array<int,9>> out;
  A r={0,1,2};
  do{
    A c={0,1,2};
    do{
      for(bool transpose:{false,true}){
        std::array<int,9> p;
        for(int i=0;i<3;i++)for(int j=0;j<3;j++)
          p[3*i+j]=transpose?3*c[j]+r[i]:3*r[i]+c[j];
        out.push_back(p);
      }
    }while(std::next_permutation(c.begin(),c.end()));
  }while(std::next_permutation(r.begin(),r.end()));
  return out;
}();

TBoard orbit_key(const std::array<Mark,9>& board,int m){
  TBoard best;
  best[0]={100,0,0};
  for(auto p:symmetries){
    for(int i=0;i<9;i++){
      bool found=false;
      auto U=board[p[i]];
      for(int j=i+1;j<9;j++){
        auto V=board[p[j]];
        int d=det(U.v,V.v);
        if(std::abs(d)!=1)continue;
        TBoard candidate;
        for(int k=0;k<9;k++){
          auto T=board[p[k]];
          int a=d*det(T.v,V.v),b=d*det(U.v,T.v);
          candidate[k]={a,b,mod(T.t-a*U.t-b*V.t,m)};
        }
        best=std::min(best,candidate);
        found=true;
        break;
      }
      if(found)break;
    }
  }
  assert(best[0][0]!=100);
  return best;
}

void print_board(const TBoard& board){
  std::cout<<"(";
  for(int i=0;i<9;i++){
    auto p=board[i];
    std::cout<<(i?", ":"")<<"("<<p[0]<<", "<<p[1]<<", "<<p[2]<<")";
  }
  std::cout<<")\n";
}

struct PositiveSets {
  std::array<Signs,9> positive{};
  Signs all=0, full=0;

  PositiveSets(){
    // Vary the additive orders. The possible lower ideals that are packet
    // matchings are exactly the subsets of individual additive axes.
    std::set<unsigned> masks;
    for(int axis=0;axis<2;axis++)for(int k=0;k<3;k++){
      unsigned v=0;
      for(int i=0;i<9;i++){
        int a=(i/3+(axis==0?i%3:3-i%3))%3;
        if(a==k)v|=1u<<i;
      }
      for(unsigned mask=v;mask;mask=(mask-1)&v)masks.insert(mask);
    }
    masks.insert(0);
    assert(masks.size()==34);
    Signs bit=1;
    for(auto mask:masks){
      all|=bit;
      if(std::bitset<9>(mask).count()==3)full|=bit;
      for(int i=0;i<9;i++)if(mask&(1u<<i))positive[i]|=bit;
      bit<<=1;
    }
  }
};

const PositiveSets signs;

using JetMask=std::bitset<256>;

struct SmallJets {
  int n;
  Mask large;
  JetMask all;
  std::vector<JetMask> valid;

  SmallJets(int m,const TorsionPrime& model,const std::vector<Mark>& labels):n(labels.size()){
    const int p=model.prime_data.p;
    for(unsigned i=0;i<model.models.size();i++){
      auto z=model.models[i];
      if(z.type<2 && z.n/std::gcd(std::gcd(z.n,z.t),std::gcd(z.a,z.b))>m)large.set(i);
    }
    valid.resize(n*n*n);
    int model_index=0;
    for(int a=0;a<m;a++)for(int b=0;b<m;b++)for(int t=0;t<=p;t++){
      std::vector<int> residue,lead;
      for(auto x:labels){
        residue.push_back(mod(x.v[0]*a+x.v[1]*b+x.t,m));
        lead.push_back(mod(t==p?x.v[0]:t*x.v[0]+x.v[1],p));
      }
      for(int i=0;i<n;i++)for(int j=0;j<n;j++)for(int k=0;k<n;k++){
        auto mask_index=(i*n+j)*n+k;
        std::array<int,3> nonzero;
        int count=0,s=0;
        for(int q:{i,j,k})if(residue[q]){nonzero[count++]=q;s+=residue[q];}
        bool ok=false;
        if(count==0)ok=mod(cub(lead[i],p)+cub(lead[j],p)+cub(lead[k],p),p)==0;
        if(count==2&&s==m)ok=mod(lead[nonzero[0]]+lead[nonzero[1]],p)==0;
        if(count==3&&m==3&&(s==4||s==5))
          for(int q:{i,j,k})if(residue[q]==(s==4?2:1))ok=lead[q]==0;
        if(ok)valid[mask_index].set(model_index);
      }
      all.set(model_index++);
    }
  }
  const JetMask& get(int a,int b,int c)const{return valid[(a*n+b)*n+c];}
};

// sign=1 aligns the earlier free label with the new one; sign=-1 negates it.
Signs shift_signs(int m,int sign,int shift,int earlier,int next){
  if(shift==0)return 0; // equality is handled separately
  auto a=signs.positive[earlier], b=signs.positive[next];
  if(sign==-1)a=~a;
  if(m==2)return a^b;
  return shift==1 ? (~a&b) : (a&~b);
}

struct StrictSearch : SearchT {
  std::vector<SmallJets> jets;
  std::set<TBoard>* orbits;
  StrictSearch(int m,int d,const std::vector<V>& points,bool use_jets,std::set<TBoard>* out,
               const std::vector<int>& prime_list)
    :SearchT(m,d,points,prime_list,false),orbits(out){
    if(use_jets)for(auto& p:primes)jets.emplace_back(m,p,labels);
  }

  void visit(int depth,Signs sign_mask,bool equal_used,const std::vector<Mask>& state,
             const std::vector<JetMask>& small,bool emit){
    visited++;
    if(depth==9){
      int g=0;
      bool torsion=false;
      for(int i=0;i<9;i++){
        torsion|=labels[id[i]].t!=0;
        for(int j=0;j<i;j++)g=std::gcd(g,det(labels[id[i]].v,labels[id[j]].v));
      }
      if(g!=1 || !torsion)return;
      terminal++;
      if(orbits){
        std::array<Mark,9> marked;
        for(int i=0;i<9;i++)marked[i]=labels[id[i]];
        auto key=orbit_key(marked,m);
        if(std::any_of(key.begin(),key.end(),[](auto p){return p[2]!=0;}))orbits->insert(key);
      }
      if(emit){
        TBoard marked;
        for(int i=0;i<9;i++){
          auto p=labels[id[i]];
          marked[i]={p.v[0],p.v[1],p.t};
        }
        print_board(marked);
      }
      return;
    }
    int s=-1,best=-1;
    for(int i=0;i<9;i++)if(!used[i]){
      int a=0,b=0;
      for(int k:lines[i/3])a+=used[k];
      for(int k:lines[3+i%3])b+=used[k];
      int score=10*((a==2)+(b==2))+a+b;
      if(score>best){s=i;best=score;}
    }
    for(int j=0;j<L;j++){
      auto q=labels[j];
      Signs allowed=sign_mask;
      bool eq=equal_used;
      for(int i=0;i<9&&allowed;i++)if(used[i]){
        auto p=labels[id[i]];
        if(std::abs(det(p.v,q.v))>delta){allowed=0;break;}
        if(id[i]==j){
          if(eq||!star(i,s)){allowed=0;break;}
          eq=true;
          allowed&=~(signs.positive[i]|signs.positive[s]);
        }else if(p.v==q.v){
          allowed&=shift_signs(m,1,mod(q.t-p.t,m),i,s);
        }else if(p.v==V{-q.v[0],-q.v[1]}){
          allowed&=shift_signs(m,-1,mod(q.t+p.t,m),i,s);
        }
      }
      if(!allowed)continue;
      auto next=state;
      used[s]=true;id[s]=j;
      if(impose(s/3,next)&&impose(3+s%3,next)){
        auto next_small=small;
        for(int k:{s/3,3+s%3})if(pos[k]>=0){
          if(branch[k]==2)allowed&=signs.full;
          for(int i:lines[k])allowed&=i==pos[k]?signs.positive[i]:~signs.positive[i];
        }
        for(unsigned p=0;p<jets.size()&&allowed;p++){
          for(int k:{s/3,3+s%3}){
            auto [i,j,l]=lines[k];
            if(used[i]&&used[j]&&used[l])next_small[p]&=jets[p].get(id[i],id[j],id[l]);
          }
          if(next_small[p].none()&&(next[p]&jets[p].large).none())allowed=0;
        }
        if(allowed)visit(depth+1,allowed,eq,next,next_small,emit);
      }
      for(int k:{s/3,3+s%3})if(std::all_of(lines[k].begin(),lines[k].end(),[&](int i){return used[i];})){
        pos[k]=-1;branch[k]=0;
      }
      used[s]=false;
    }
  }

  void start(int cell,V first,V second,bool emit){
    auto label=[&](V v,int t){
      for(int i=0;i<L;i++)if(labels[i].v==v&&labels[i].t==t)return i;
      std::abort();
    };
    for(int a=0;a<m;a++)for(int b=0;b<m;b++){
      V pair={a,b};
      bool minimal=true;
      for(int i=0;i<m;i++)for(int j=0;j<m;j++)
        if(V{mod(a+first[0]*i+first[1]*j,m),mod(b+second[0]*i+second[1]*j,m)}<pair)
          minimal=false;
      if(!minimal)continue;
      id[0]=label(first,a);id[cell]=label(second,b);
      used[0]=used[cell]=true;
      std::vector<Mask> state(primes.size());
      for(unsigned p=0;p<primes.size();p++)
        for(unsigned i=0;i<primes[p].models.size();i++)state[p].set(i);
      std::vector<JetMask> small;
      for(auto& jet:jets)small.push_back(jet.all);
      // Start the Part II mask with every old model: impose() may prune only
      // when the larger and smaller models both fail the reduction equations.
      visit(2,m==3?signs.full:signs.all,false,state,small,emit);
      used[0]=used[cell]=false;
    }
  }
};
}

int main(int argc,char** argv){
  int delta=argc>1?std::atoi(argv[1]):1;
  int m=argc>2?std::atoi(argv[2]):2;
  bool emit=false,jets=false,deduplicate=false,calibration=false;
  for(int i=3;i<argc;i++){
    std::string flag=argv[i];
    if(flag=="--emit")emit=true;
    if(flag=="--jets")jets=true;
    if(flag=="--orbits")deduplicate=true;
    if(flag=="--calibration")calibration=true;
  }
  assert(!emit||!deduplicate);
  assert((delta==1||delta==2)&&(m==2||m==3));
  // Delta 1 allows three unoriented labels and two nonopposite physical
  // lifts per label. The three index-two HNF charts are below.
  if(delta==1){
    std::cout<<"torsion "<<m<<" delta 1 survivors 0\n";
    return 0;
  }
  std::set<TBoard> orbits;
  for(int h:{1,2})for(int b=0;b<h;b++){
    if(calibration && (h!=2 || b!=1))continue;
    int k=2/h;
    std::vector<V> points;
    for(int x=-2;x<=2;x++)for(int y=-2;y<=2;y++)
      if((x||y)&&y%k==0&&(x-b*(y/k))%h==0)points.push_back({(x-b*(y/k))/h,y/k});
    auto primes=calibration?std::vector<int>{5}:std::vector<int>{5,11,17,23};
    StrictSearch search(m,delta,points,jets,deduplicate?&orbits:nullptr,primes);
    search.start(1,{2/h,0},{-b*(2/k)/h,2/k},emit);
    if(!calibration)search.start(4,{2/h,0},{-b*(2/k)/h,2/k},emit);
    std::cout<<"torsion "<<m<<" delta 2 chart "<<h<<" "<<b
             <<" nodes "<<search.visited<<" survivors "<<search.terminal<<std::endl;
  }
  if(deduplicate){
    std::cout<<"torsion "<<m<<" delta 2 orbits "<<orbits.size()<<std::endl;
    for(const auto& board:orbits)print_board(board);
  }
}
