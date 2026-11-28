PPY25S02L · Skill laboratory · 2 credits · UNIT I · 12 HOURS
# Scientific Programming using C++
Least-square fitting · Curriculum pages 44–45 · First-edition study notes

Abstract. A curriculum-aligned Unit I study chapter with definitions, derivations or applied frameworks, worked examples, practice and an original mock assessment. Later units are reserved for future coursework.

## 1. Unit I syllabus & mastery checklist



-  C++ introduction, I/O and control statements
-  Loops, arrays, pointers, GNUplot
-  Quadratic roots with complex data types
-  Least-square fitted curve for data

## 2. Lecture notes and derivations


### 1. Programming foundations

Compile C++17 with g++ -std=c++17 -Wall -Wextra file.cpp -o program, run ./program. Use std::cin/std::cout for I/O, if/else for branches, for/while for iteration, std::vector<double> for dynamically sized arrays. A pointer stores an address: double x=2; double* p=&x; *p reads x. Never dereference null, dangling or out-of-bounds pointers. Prefer vectors and references for safe ownership. Use explicit types, validate input, and keep units in comments. GNUplot can read two columns of data using plot 'fit.dat' using 1:2 with points.




### 2. Quadratic roots

Starting ax²+bx+c=0, a≠0, complete square: (x+b/(2a))²=(b²−4ac)/(4a²). Thus $x_\pm=(-b\pm\sqrt{b^2-4ac})/(2a)$. Negative discriminant requires complex arithmetic (std::complex<double>, std::sqrt). If a=0, solve bx+c=0 separately, including inconsistent and identity cases. When b is large, subtractive cancellation can ruin the smaller real root; for real discriminant ≥0, q=−(b+copysign(√D,b))/2, roots q/a and c/q when q≠0. Validate residual ax²+bx+c.




### 3. Least-square regression derivation

Fit y_i≈a+b x_i minimizing $\chi^2=\sum_i[y_i-a-bx_i]^2$. Partial derivatives give Σy=na+bΣx and Σxy=aΣx+bΣx². Solve: $b=[n\sum xy-\sum x\sum y]/[n\sum x^2-(\sum x)^2]$, a=ȳ−b x̄. Numerically stable centered form b=Σ(x−x̄)(y−ȳ)/Σ(x−x̄)². Denominator must be nonzero. Residuals r_i=y_i−a−bx_i obey Σr=Σxr=0. For independent known σ_i, use weights 1/σ_i²; polynomial least squares uses design matrix X, minimizes ||Xβ−y||², normal equations XᵀXβ=Xᵀy; prefer QR/SVD over forming XᵀX for ill-conditioned fits.




### 4. Uncertainty and validation

For independent equal variance noise and n>2, s²=Σr_i²/(n−2), Var(b)=s²/Σ(x_i−x̄)², Var(a)=s²[1/n+x̄²/Σ(x_i−x̄)²]. Check residual patterns; R²=1−SSE/SST when SST>0. A high R² does not prove causation or correct model. For labs include objective, method, algorithm, source, sample input/output, residual, inference and known limitations.




### Practical source files

Use lab/quadratic.cpp and lab/least_squares.cpp. The latter outputs fit.dat with x, observed y, fitted y. Plot with lab/fit.gp or run gnuplot -persist lab/fit.gp from the directory containing fit.dat. Data are demonstration data, not measurements.




### Formula sheet


$
b=\frac{\sum (x_i-\bar x)(y_i-\bar y)}{\sum(x_i-\bar x)^2},\qquad a=\bar y-b\bar x.
$


Source: quadratic.cpp · least_squares.cpp · fit.gp



## 3. Worked examples and assignment


### Worked 1 — Complex roots

x²+2x+5=0 gives D=−16. x=(−2±4i)/2=−1±2i. Substitute to verify zero residual.




### Worked 2 — Linear fit

Data (0,1),(1,3),(2,5) have means x̄=1,ȳ=3; numerator 4, denominator 2, b=2, a=1, SSE=0.




### Worked 3 — Noisy fit

For (0,1),(1,2),(2,4), x̄=1,ȳ=7/3, b=3/2, a=5/6. Predicted 5/6,7/3,23/6; residuals 1/6,−1/3,1/6, SSE=1/6.




### Lab assignment

Modify inputs to test linear/degenerate quadratic cases; read a dataset from CSV; compare fit coefficients and residuals with hand calculations; plot residuals.



## 4. Original mock assessment
Practice only — not an official exam pattern. Attempt before revealing solutions.



### Practical mock (30 marks · 60 min)

1. Explain pointer dereference and vector indexing; identify one unsafe operation. (5)


2. Write a program for all quadratic cases, including complex roots. (10)


3. Derive and implement least-square line fit; report a,b and residuals for (0,1),(1,2),(2,4). (15)



**Reveal answer key and marking guidance**

1. Pointer holds address; *p reads pointed object; invalid dereference or out-of-range index is unsafe.


2. See lab/quadratic.cpp, handle a=0 separately; complex square root supports D<0.


3. Differentiate SSE to get normal equations; a=5/6, b=1.5, SSE=1/6; see lab/least_squares.cpp.



## 5. Semester roadmap

Unit | Topic | Status | 
Unit 2 | Numerical integration | Planned — notes not yet written | 
Unit 3 | Numerical solutions to ODE | Planned — notes not yet written | 
Unit 4 | Fourier analysis | Planned — notes not yet written | 
Unit 5 | Matrix eigenvalues | Planned — notes not yet written | 

## 6. References & source
Curriculum: SRMIST, M.Sc. Applied Physics with Specialization in Quantum Technology, Regulations 2025, 2026–27, pp. 44–45. Study references (not quotations): Press et al., Numerical Recipes in C++; Giordano & Nakanishi, Computational Physics; C++ standard library.

Plain-text notes source · All courses
