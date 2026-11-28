set xlabel 'x'
set ylabel 'y'
plot 'fit.dat' using 1:2 with points title 'observed', '' using 1:3 with lines title 'fit'
