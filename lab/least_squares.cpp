#include <iostream>
#include <fstream>
#include <vector>
#include <numeric>
int main(){std::vector<double>x{0,1,2},y{1,2,4};auto n=x.size();double xm=std::accumulate(x.begin(),x.end(),0.0)/n,ym=std::accumulate(y.begin(),y.end(),0.0)/n,num=0,den=0;for(size_t i=0;i<n;++i){num+=(x[i]-xm)*(y[i]-ym);den+=(x[i]-xm)*(x[i]-xm);}if(den==0)return 1;double b=num/den,a=ym-b*xm,sse=0;std::ofstream f("fit.dat");if(!f)return 2;for(size_t i=0;i<n;++i){double pred=a+b*x[i],r=y[i]-pred;sse+=r*r;f<<x[i]<<' '<<y[i]<<' '<<pred<<'\n';}std::cout<<"a="<<a<<" b="<<b<<" SSE="<<sse<<'\n';}
