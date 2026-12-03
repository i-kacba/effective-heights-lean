// Part V's maximal-minor search with restartable charts and the torsion repeat cut.
#define PART5_SEARCH_LIBRARY
#include "part5_search.cpp"

int main(int argc,char** argv){
  bool calibration=argc==4&&std::string(argv[3])=="--calibration";
  bool reference=argc==4&&std::string(argv[3])=="--reference";
  if(argc!=3&&argc!=5&&!calibration&&!reference)return 1;
  int delta=std::atoi(argv[1]),order=std::atoi(argv[2]);
  int chart_h=argc==5?std::atoi(argv[3]):0;
  int chart_b=argc==5?std::atoi(argv[4]):0;
  if(delta<1||order<1||order>3)return 1;
  if(argc==5&&(chart_h<1||delta%chart_h||chart_b<0||chart_b>=chart_h))return 1;
  if(calibration && (delta!=2||order==1))return 1;
  Search run(delta,order,delta,!calibration,!calibration,!calibration);
  run.allow_repeats=order==1||calibration;
  run.flex_descent=order==3&&!calibration;
  run.prefix_domains=!reference;
  for(int h=1;h<=delta;h++)if(delta%h==0)for(int b=0;b<h;b++){
    if(chart_h&&(chart_h!=h||chart_b!=b))continue;
    if(calibration&&(h!=2||b!=1))continue;
    int k=delta/h;
    run.setup(h,b,k,calibration);
    auto emitted=run.accepted;
    auto complete=run.nodes[9];
    auto lift=run.lifted_rejected;
    auto dup=run.duplicates;
    run.pivot(1,{k,0},{-b,h});
    if(!calibration)run.pivot(4,{k,0},{-b,h});
    std::cout<<std::flush;
    std::cerr<<"chart "<<h<<" "<<b<<" completed "<<run.nodes[9]-complete
             <<" lift-rejected "<<run.lifted_rejected-lift<<" duplicates "<<run.duplicates-dup
             <<" emitted "<<run.accepted-emitted<<std::endl;
  }
}
