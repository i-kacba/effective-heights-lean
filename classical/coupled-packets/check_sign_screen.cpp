// Feed abstract sign data to the actual production screens.
#define COUPLED_CHECK_SIGN_SCREEN
#ifdef CHECK_TORSION
#include "torsion_small.cpp"
#else
#include "bounded.cpp"
#endif

// Each line gives the type (0, A=1, C=2), six forced slots, then
// the counts and endpoints of opposite and equal pairs.
static void read_pairs(std::vector<std::pair<int,int>>& pairs){
  int count;
  std::cin>>count;
  pairs.resize(count);
  for(auto& [a,b]:pairs)std::cin>>a>>b;
}

int main(){
#ifdef CHECK_TORSION
  std::vector<V> points;
  for(int i=0;i<9;i++)points.push_back({i+1,0});
  SearchT search(2,1,points,{},false);
  for(int i=0;i<9;i++)search.id[i]=2*i;
#else
  std::set<B> unused;
  Search search(1,1,0,1,2,unused);
#endif
  int type;
  while(std::cin>>type){
    for(int& p:search.pos)std::cin>>p;
    read_pairs(search.opp);
    read_pairs(search.eq);
#ifdef CHECK_TORSION
    for(int k=0;k<6;k++)search.branch[k]=search.pos[k]<0?0:type;
    std::cout<<search.sign_pass()<<'\n';
#else
    for(int k=0;k<6;k++)search.kind[k]=search.pos[k]<0?0:type;
    std::cout<<search.signs_pass()<<'\n';
#endif
  }
  return 0;
}
