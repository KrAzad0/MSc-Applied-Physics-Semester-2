#include <iostream>
#include <complex>
#include <cmath>
int main(){ double a,b,c; std::cout<<"a b c: "; if(!(std::cin>>a>>b>>c)) return 1; if(a==0){if(b!=0) std::cout<<-c/b<<'\n'; else std::cout<<(c==0?"All x":"No solution")<<'\n'; return 0;} double d=b*b-4*a*c; std::complex<double> x,y; if(d>=0){double q=-0.5*(b+std::copysign(std::sqrt(d),b)); if(q==0) x=y=-b/(2*a); else {x=q/a;y=c/q;}}else{auto sd=std::sqrt(std::complex<double>(d,0));x=(-b+sd)/(2*a);y=(-b-sd)/(2*a);} for(auto z:{x,y})std::cout<<z<<" residual "<<std::abs(a*z*z+b*z+c)<<'\n';}
