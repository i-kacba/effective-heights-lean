// REFEREE COPY of classical/coupled-packets/torsion_small.cpp (commit d6be1b9):
// sign_pass uses orderings of the additive rows/columns (same fix as
// part2_bounded_fixed.cpp) and drops the unproved |S| >= 2 cut at Delta = 1.
// Bounded torsion sieve with good/bad reduction tests (Delta=1 or 2).
#define main local_screen_program
#include "local_screen.cpp"
#undef main
#include <bitset>
#include <map>
#include <set>

using Mask=std::bitset<1200>;

int axistype(int i,int j){
  if ((i/3+i%3-j/3-j%3+6)%3==0) return 0;
  if ((i/3-i%3-j/3+j%3+6)%3==0) return 1;
  return -1;
}

struct Mark {V v; int t;};
struct Residue {
  int n, a,b,t,type;
  // type 0 or 1 = good model; 2 = bad C2; 3 = bad C3.
};
struct TorsionPrime {
  Prime prime_data;
  std::vector<Residue> models;
  std::vector<Mask> tab;
  int L,m;
  TorsionPrime(int p,int m0,const std::vector<Mark>& labels):prime_data(p),L(labels.size()),m(m0){
    int n=p+1;
    for(int model=0;model<(m==2?2:1);model++)
      for(int a=0;a<n;a++)for(int b=0;b<n;b++)
        models.push_back({n,a,b,n/m,model});
    for(int a=0;a<m;a++)for(int b=0;b<m;b++)
      models.push_back({m,a,b,1,m});
    assert(models.size()<=1200);
    tab.resize(L*L*L);
    for(int i=0;i<L;i++)for(int j=0;j<L;j++)for(int k=0;k<L;k++){
      Mask mask;
      for(int n=0;n<(int)models.size();n++){
        auto g=models[n];
        auto image=[&](Mark x){return mod(x.v[0]*g.a+x.v[1]*g.b+x.t*g.t,g.n);};
        int a=image(labels[i]),b=image(labels[j]),c=image(labels[k]);
        bool ok;
        if(g.type<=1)
          ok=prime_data.valid[g.type][(a*g.n+b)*g.n+c];
        else if(g.type==2)
          ok=(a+b+c)%2==0;
        else
          ok=(a==1||b==1||c==1)==(a==2||b==2||c==2);
        if(ok)mask.set(n);
      }
      tab[(i*L+j)*L+k]=mask;
    }
  }
  const Mask& get(int i,int j,int k)const {return tab[(i*L+j)*L+k];}
};
struct SearchT {
  int m,L,delta;
  bool store;
  std::vector<Mark> labels;
  std::vector<TorsionPrime> primes;
  std::array<int,9> id;
  std::array<bool,9> used={};
  std::array<int,6> pos{}, branch{};
  std::vector<std::pair<int,int>> eq,opp;
  std::vector<std::array<int,9>> results;
  std::size_t visited=0,terminal=0;

  SearchT(int m0,int d,const std::vector<V>& points,const std::vector<int>& ps,bool keep)
    :m(m0),delta(d),store(keep) {
    for(V v:points)
      for(int t=0;t<m;t++)labels.push_back({v,t});
    L=labels.size();pos.fill(-1);
    for(int p:ps)primes.emplace_back(p,m,labels);
  }
  bool exact_opp(int i,int j)const{
    V a=labels[i].v,b=labels[j].v;
    return a[0]==-b[0]&&a[1]==-b[1]&&(labels[i].t+labels[j].t)%m==0;
  }
  bool star(int i,int j)const{return i/3==j/3||i%3==j%3;}

  bool sign_pass(){
    // There are exactly eight distinct actual points and two inverse pairs.
    // Free cosets have at most one physical point of each ordinate sign.
    A rows={0,1,2};
    do{
      A cols={0,1,2};
      do{
        bool ok=true;
        for(auto [i,j]:opp){
          int r=(i/3+i%3)%3,c=(i/3-i%3+3)%3;
          if(axistype(i,j)==0?r!=rows[0]:c!=cols[0]){ok=false;break;}
        }
        if(!ok)continue;
        // REFEREE FIX: rows/cols are orderings of the additive rows/columns.
        auto cellof=[](int a,int b){int pr=(2*(a+b))%3,pc=((2*(a-b))%3+3)%3;return 3*pr+pc;};
        std::array<int,9> layout;
        for(int x=0;x<3;x++)for(int y=0;y<3;y++)layout[3*x+y]=cellof(rows[x],cols[y]);
        bool positive_delta=m==3||std::find(branch.begin(),branch.end(),2)!=branch.end();
        for(bool vertical:{false,true})for(int count=0;count<=3;count++){
          if(positive_delta&&count!=3)continue; // REFEREE: count<2 cut removed
          unsigned mask=0;
          for(int i=0;i<count;i++)mask|=1u<<layout[vertical?3*i:i];
          ok=true;
          for(auto [i,j]:opp)if(((mask>>i)&1)==((mask>>j)&1)){ok=false;break;}
          if(!ok)continue;
          for(auto [i,j]:eq)if(((mask>>i)&1)||((mask>>j)&1)){ok=false;break;}
          if(!ok)continue;
          for(int i=0;i<9&&ok;i++)for(int j=0;j<i;j++)
            if(id[i]!=id[j] && labels[id[i]].v==labels[id[j]].v &&
               ((mask>>i)&1)==((mask>>j)&1)){ok=false;break;}
          if(!ok)continue;
          for(int k=0;k<6&&ok;k++)if(pos[k]>=0)
            for(int j:lines[k])if(bool(mask&(1u<<j))!=(j==pos[k])){ok=false;break;}
          if(ok)return true;
        }
      }while(std::next_permutation(cols.begin(),cols.end()));
    }while(std::next_permutation(rows.begin(),rows.end()));
    return false;
  }

  bool impose(int k,std::vector<Mask>& state){
    auto l=lines[k];
    if(!used[l[0]]||!used[l[1]]||!used[l[2]])return true;
    int a=id[l[0]],b=id[l[1]],c=id[l[2]];
    V x=labels[a].v,y=labels[b].v,z=labels[c].v;
    std::array<int,3> word={det(y,z),det(z,x),det(x,y)};
    int g=std::gcd(word[0],std::gcd(word[1],word[2]));
    if(!g&& a!=b&&a!=c&&b!=c)return false;
    if(g)for(int& w:word)w/=g;
    bool exact=mod(word[0]*labels[a].t+word[1]*labels[b].t+word[2]*labels[c].t,m)==0;
    if(g&&exact){
      if(a!=b&&a!=c&&b!=c){
        A u=word,v={-word[0],-word[1],-word[2]};
        std::sort(u.begin(),u.end());std::sort(v.begin(),v.end());
        A shape=std::min(u,v);
        if(shape==A{-1,-1,1}||shape==A{-2,1,1}){
          int type=shape==A{-1,-1,1}?1:2;
          if(type==1&&m==3)return false;
          for(int i=0;i<6;i++)if(branch[i]&&(branch[i]!=type||((k<3)!=(i<3))))return false;
          for(int i=0;i<3;i++)if(word[i]*word[(i+1)%3]<0&&word[i]*word[(i+2)%3]<0)pos[k]=l[i];
          branch[k]=type;
        }else if(shape!=A{-2,0,1}&&shape!=A{-2,-2,1}&&shape!=A{-2,-1,2}
                 &&shape!=A{-2,-2,-1}&&shape!=A{-1,0,1}){
          return false;
        }
      }
    }
    for(int t=0;t<(int)primes.size();t++){
      state[t]&=primes[t].get(a,b,c);
      if(state[t].none())return false;
    }
    return true;
  }
  void run(int depth,const std::vector<Mask>& state){
    visited++;
    if(depth==9){
      if(delta==1&&(eq.size()!=1||opp.size()!=2))return;
      int det_gcd=0;
      for(int i=0;i<9;i++)for(int j=0;j<i;j++)
        det_gcd=std::gcd(det_gcd,det(labels[id[i]].v,labels[id[j]].v));
      if(det_gcd!=1)return;
      bool t=false;for(int u:id)t|=labels[u].t!=0;
      if(t&&sign_pass()){
        terminal++;
        if(store)results.push_back(id);
      }
      return;
    }
    int s=-1,best=-1;
    for(int i=0;i<9;i++)if(!used[i]){
      int row=0,col=0;
      for(int k:lines[i/3])row+=used[k];
      for(int k:lines[3+i%3])col+=used[k];
      int score=10*((row==2)+(col==2))+row+col;
      if(score>best){s=i;best=score;}
    }
    for(int j=0;j<L;j++){
      int ep=eq.size();
      unsigned axes=0,existing=0;
      for(auto [i,k]:opp)axes|=1u<<axistype(i,k);
      bool ok=true;
      for(int i=0;i<9;i++)if(used[i]){
        if(std::abs(det(labels[id[i]].v,labels[j].v))>delta){ok=false;break;}
        if(id[i]==j&&(!star(i,s)||++ep>1)){ok=false;break;}
        if(labels[id[i]].v==labels[j].v&&id[i]!=j)existing|=1u<<id[i];
        if(exact_opp(id[i],j)){
          int ax=axistype(i,s);
          if(star(i,s)||ax<0||(axes&(1u<<ax))){ok=false;break;}
          axes|=1u<<ax;
        }
      }
      if(!ok||(existing&(existing-1)))continue; // at most two physical lifts per free class
      std::vector<Mask> next=state;
      used[s]=true;id[s]=j;
      if(impose(s/3,next)&&impose(3+s%3,next)){
        int e0=eq.size(),o0=opp.size();
        for(int i=0;i<9;i++)if(used[i]&&i!=s){
          if(id[i]==j)eq.push_back({i,s});
          if(exact_opp(id[i],j))opp.push_back({i,s});
        }
        run(depth+1,next);
        eq.resize(e0);opp.resize(o0);
      }
      for(int k:{s/3,3+s%3})
        if(std::count_if(lines[k].begin(),lines[k].end(),[&](int i){return used[i];})==3){
          pos[k]=-1;branch[k]=0;
        }
      used[s]=false;
    }
  }
  void pivot(int p,V first,V second){
    auto label_index=[&](V v,int t){
      for(int i=0;i<L;i++)if(labels[i].v==v&&labels[i].t==t)return i;
      std::abort();
    };
    for(int a=0;a<m;a++)for(int b=0;b<m;b++){
      V pair={a,b};
      bool minimal=true;
      for(int i=0;i<m;i++)for(int j=0;j<m;j++)
        if(V{mod(a+first[0]*i+first[1]*j,m),mod(b+second[0]*i+second[1]*j,m)}<pair)minimal=false;
      if(!minimal)continue;
      id[0]=label_index(first,a);id[p]=label_index(second,b);
      used[0]=used[p]=true;
      std::vector<Mask> state(primes.size());
      for(unsigned t=0;t<primes.size();t++)for(unsigned i=0;i<primes[t].models.size();i++)state[t].set(i);
      run(2,state);
      used[0]=used[p]=false;
    }
  }
};

void chart(int m,int delta,const std::vector<V>& points,V first,V second,bool store){
    SearchT run(m,delta,points,{5,11,17,23},store);
    run.pivot(1,first,second);run.pivot(4,first,second);
    std::cout<<"torsion "<<m<<" delta "<<delta<<" nodes "<<run.visited<<" survivors "<<run.terminal<<"\n";
    for(auto r:run.results){
      std::cout<<"(";
      for(int i=0;i<9;i++){
        auto p=run.labels[r[i]];
        std::cout<<(i?", ":"")<<"("<<p.v[0]<<", "<<p.v[1]<<", "<<p.t<<")";
      }
      std::cout<<")\n";
    }
    std::cout<<std::flush;
}

int main(int argc,char** argv){
  int delta=argc>1?std::atoi(argv[1]):1;
  bool store=argc<=3||std::string(argv[3])!="--counts-only";
  assert(delta==1||delta==2);
  for(int m:{2,3}){
    if(argc>2&&m!=std::atoi(argv[2]))continue;
    if(delta==1){
      for(int s:{-1,1})chart(m,1,{{1,0},{0,1},{1,s},{-1,0},{0,-1},{-1,-s}},
                              {1,0},{0,1},store);
      continue;
    }
    for(int h:{1,2})for(int b=0;b<h;b++){
      int k=2/h;
      std::vector<V> points;
      for(int x=-2;x<=2;x++)for(int y=-2;y<=2;y++)
        if((x||y)&&y%k==0&&(x-b*(y/k))%h==0)points.push_back({(x-b*(y/k))/h,y/k});
      chart(m,2,points,{2/h,0},{-b*(2/k)/h,2/k},store);
    }
  }
}
