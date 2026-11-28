# Foundations of Electromagnetism — Unit I

Edition 03 · Original curriculum-aligned lecture notes

## 1. Mathematical preliminaries
### 1.1 Coordinates and differential operators
Use SI throughout. Let \(\mathbf r=(x,y,z)\), \(r=|\mathbf r|\), and \(\hat{\mathbf r}=\mathbf r/r\). The source point is \(\mathbf r'\), observation point \(\mathbf r\), and separation \(\mathbf R=\mathbf r-\mathbf r'\). The nabla operator differentiates with respect to the observation coordinate unless explicitly primed.
\[\nabla=\hat{\mathbf x}\partial_x+\hat{\mathbf y}\partial_y+\hat{\mathbf z}\partial_z.\tag{1}\]
For a scalar f, \(df=\partial_x f\,dx+\partial_y f\,dy+\partial_z f\,dz=\nabla f\cdot d\mathbf r\). Hence the directional derivative along a unit vector n is n·∇f. For a vector A, \(\nabla\cdot\mathbf A=\partial_xA_x+\partial_yA_y+\partial_zA_z\), and \((\nabla\times\mathbf A)_i=\epsilon_{ijk}\partial_jA_k\). The Laplacian is \(\nabla^2f=\partial_x^2f+\partial_y^2f+\partial_z^2f\).
### 1.2 Integral theorems from local definitions
A rectangular cell of volume dx dy dz has net x-face flux \([A_x(x+dx)-A_x(x)]dy\,dz=(\partial_x A_x)dV+o(dV)\); the other pairs similarly give \(\partial_y A_y\) and \(\partial_z A_z\). Sum over cells; opposite fluxes on internal faces cancel. In the continuum limit:
\[\oint_{\partial V}\mathbf A\cdot d\mathbf a=\int_V\nabla\cdot\mathbf A\,dV.\tag{2}\]
For a small positively oriented xy rectangle, the circulation equals \(A_x(x,y)dx+A_y(x+dx,y)dy-A_x(x,y+dy)dx-A_y(x,y)dy\). Taylor expand to first order; the result is \((\partial_xA_y-\partial_yA_x)dx\,dy\). Tiling an oriented surface makes internal edges cancel and yields Stokes' theorem:
\[\oint_{\partial S}\mathbf A\cdot d\boldsymbol\ell=\int_S(\nabla\times\mathbf A)\cdot d\mathbf a.\tag{3}\]
For sufficiently smooth fields mixed partial derivatives commute. Thus \(\nabla\times\nabla f=0\) and \(\nabla\cdot(\nabla\times\mathbf A)=0\). Contracting two Levi-Civita symbols in \(\epsilon_{ijk}\epsilon_{klm}\partial_j\partial_l A_m\) gives
\[\nabla\times(\nabla\times\mathbf A)=\nabla(\nabla\cdot\mathbf A)-\nabla^2\mathbf A.\tag{4}\]
The product rule gives \(\nabla\cdot(f\nabla g)=\nabla f\cdot\nabla g+f\nabla^2g\); integrate using (2) to obtain Green's first identity.
### 1.3 Symmetry and coordinate formulas
Cartesian, cylindrical and spherical coordinates are selected by the source symmetry, not convenience alone. For a radial spherical field \(A_r(r)\hat r\), a thin shell has net flux \(4\pi[(r+dr)^2 A_r(r+dr)-r^2 A_r(r)]\) divided by volume \(4\pi r^2 dr\), giving \(\nabla\cdot\mathbf A=r^{-2}d(r^2A_r)/dr\). A radial scalar therefore satisfies \(\nabla^2f=r^{-2}(r^2f')'\). Cylindrical radial divergence similarly is \(s^{-1}(sA_s)'\); for an azimuthal field \(A_\varphi(s)\), the axial curl is \(s^{-1}(sA_\varphi)'\) from circulation around an annular sector. Area elements: sphere \(r^2\sin\theta\,d\theta d\varphi\); cylindrical side \(s\,d\varphi dz\).
## 2. Electrostatics before Maxwell: Coulomb and Gauss
### 2.1 Coulomb law and charge distributions
Coulomb's experimentally established inverse-square law is \(\mathbf F_{12}=q_1q_2(\mathbf r_1-\mathbf r_2)/(4\pi\epsilon_0|\mathbf r_1-\mathbf r_2|^3)\). Define electric field by force per test charge in the limit of negligible disturbance. Linear superposition gives \(\mathbf E=\sum_i q_i\mathbf R_i/(4\pi\epsilon_0R_i^3)\). For continuous charge, replace q_i by \(dq=\lambda d\ell,\sigma da,\rho dV\) as appropriate.
\[\mathbf E(\mathbf r)=\frac1{4\pi\epsilon_0}\int\frac{\rho(\mathbf r')\mathbf R}{R^3}d^3r'.\tag{5}\]
This is the electrostatic field; instantaneous Coulomb integration alone does not describe arbitrary moving charges.
### 2.2 Integral Gauss law for arbitrary surface
For a point source, an oriented area da subtends signed solid angle \(d\Omega=\hat R\cdot d\mathbf a/R^2\). Thus \(d\Phi_E=q\,d\Omega/(4\pi\epsilon_0)\). For a closed surface excluding the source itself, the signed solid angle integral equals 4π when the source is inside and zero when outside (oriented rays crossing a closed boundary cancel in pairs except for net winding). Sum charges and integrate a continuous distribution:
\[\oint_S\mathbf E\cdot d\mathbf a=\frac{Q_{\rm enc}}{\epsilon_0}.\tag{6}\]
Only the enclosed charge contributes to the net flux; external charges can contribute to the field on the surface.
### 2.3 Differential Gauss law and singularities
Insert (2) into (6): \(\int_V[\nabla\cdot\mathbf E-\rho/\epsilon_0]dV=0\). Since V is arbitrary, the integrand vanishes wherever continuous. For point charges, \(\nabla\cdot(\hat r/r^2)=r^{-2}(r^2/r^2)'=0\) at r>0, but sphere flux is 4π. For smooth compactly supported test function f, integrate by parts outside a ball of radius a. The inner normal points toward origin; \(-\int_{r>a}(\hat r/r^2)\cdot\nabla f\,dV=\int f(a\hat r)d\Omega\to4\pi f(0)\). Therefore
\[\nabla\cdot(\mathbf r/r^3)=4\pi\delta^3(\mathbf r),\qquad\nabla\cdot\mathbf E=\rho/\epsilon_0.\tag{7}\]
This resolves the apparent contradiction of zero divergence away from a point source and nonzero total flux.
### 2.4 Symmetric charge distributions, step by step
Spherical shell radius a, charge Q uniform: symmetry makes E radial and constant on a concentric Gaussian sphere. For r<a, Q_enc=0, so E=0. For r>a, \(4\pi r^2E=Q/\epsilon_0\). A uniform solid sphere has \(Q_{\rm enc}=\rho(4\pi r^3/3)\) inside, giving \(E=\rho r/(3\epsilon_0)\); outside use total Q. Infinite line: cylinder radius s and length L encloses λL; caps give no flux and side flux=2πsLE, hence E=λ/(2πε₀s). Infinite sheet: reflection symmetry makes fields opposite on two sides, pillbox flux=2EA, charge=σA, hence magnitude σ/(2ε₀). Two oppositely charged infinite plates superpose to E=σ/ε₀ between plates and zero outside. These results require the stated symmetries; Gauss law alone does not determine an arbitrary E.
## 3. Scalar potential, Poisson and Laplace equations
### 3.1 Conservative field and potential
Electrostatic work on charge q moving from a to b is \(W=q\int_a^b\mathbf E\cdot d\boldsymbol\ell\). For a point source, \(\mathbf E=-\nabla[q/(4\pi\epsilon_0r)]\) since \(d(r^{-1})/dr=-r^{-2}\). Superposition extends this relation:
\[\phi(\mathbf r)=\frac1{4\pi\epsilon_0}\int\frac{\rho(\mathbf r')}{R}d^3r',\quad\mathbf E=-\nabla\phi.\tag{8}\]
Here φ(∞)=0 for localized sources. Along any path, \(d\phi=\nabla\phi\cdot d\ell=-\mathbf E\cdot d\ell\), so \(\phi_b-\phi_a=-\int_a^b\mathbf E\cdot d\ell\). Consequently closed circulation vanishes and by Stokes ∇×E=0. Conversely curl-free implies a scalar potential on simply connected domains (or whenever all closed circulations vanish). Potential is defined up to a constant; infinite line/sheet generally cannot use zero at infinity.
### 3.2 Poisson equation and Green function
Take divergence of (8), insert (7):
\[\nabla^2\phi=-\rho/\epsilon_0,\qquad \nabla^2\phi=0\quad(\rho=0).\tag{9}\]
Since \(\nabla(1/R)=-\mathbf R/R^3\), (7) implies \(\nabla^2(1/R)=-4\pi\delta^3(\mathbf R)\). Thus (8) solves Poisson with decay at infinity. In a finite domain a harmonic correction enforces boundary data; source integral alone generally is insufficient.
### 3.3 Uniqueness
Let φ₁ and φ₂ solve the same Poisson problem with equal Dirichlet boundary data; w=φ₁−φ₂ obeys ∇²w=0 and w=0 on boundary. Green's identity yields
\[\int_V|\nabla w|^2dV=\oint_{\partial V}w\partial_nw\,da-\int_Vw\nabla^2w\,dV=0.\tag{10}\]
Hence ∇w=0 and w is constant in each connected component, zero by boundary data. For identical Neumann normal derivatives the boundary integral also vanishes, so uniqueness is up to a constant, provided compatible data are imposed (integral normal derivative equals −Q/ε₀). Electrostatic boundary-value methods are justified by uniqueness.
### 3.4 Solve Poisson for a uniform charged sphere
Inside radius a, \((r^2\phi')'=-\rho r^2/\epsilon_0\). Integrate once: \(r^2\phi'=-\rho r^3/(3\epsilon_0)+C_1\). Regularity sets C₁=0. Integrate again: \(\phi_{\rm in}=-\rho r^2/(6\epsilon_0)+C_2\). Outside Laplace: \((r^2\phi')'=0\) gives φ_out=A+B/r; decay A=0. E_n continuity without surface sheet gives B=ρa³/(3ε₀). Match φ at r=a: C₂=ρa²/(2ε₀). Therefore
\[\phi_{\rm in}=\frac{\rho(3a^2-r^2)}{6\epsilon_0},\qquad \phi_{\rm out}=\frac{\rho a^3}{3\epsilon_0r}.\tag{11}\]
Differentiation recovers Gauss field. At r=0 field zero, potential finite.
### 3.5 Separation of variables in Laplace equation
Between parallel plates x=0,a with φ(0)=0 and φ(a)=V₀, translational symmetry gives φ''=0. Integrate twice: φ=Ax+B=V₀x/a; E_x=−V₀/a. For azimuth-independent spherical coordinates,
\[\frac1{r^2}\partial_r(r^2\partial_r\phi)+\frac1{r^2\sin\theta}\partial_\theta(\sin\theta\,\partial_\theta\phi)=0.\tag{12}\]
Substitute φ=R(r)Θ(θ), divide by RΘ/r² and separate: \((r^2R')'/R=l(l+1)\), \((\sin\theta\,\Theta')'/(\sin\theta\,\Theta)=-l(l+1)\). With u=cosθ, angular equation \((1-u^2)\Theta_{uu}-2u\Theta_u+l(l+1)\Theta=0\) has regular Legendre polynomial solutions \(P_l(u)\), l nonnegative integer. Radial trial R=r^p gives p(p+1)=l(l+1), p=l or −l−1. General axisymmetric harmonic expansion:
\[\phi=\sum_{l=0}^\infty(A_lr^l+B_lr^{-l-1})P_l(\cos\theta).\tag{13}\]
For boundary φ(a,θ)=V₀cosθ, only l=1. Interior regular gives V₀r cosθ/a; exterior decaying gives V₀a²cosθ/r². For general boundary f(u), coefficients at r=a follow by multiplying by \(P_l\) and integrating using \(\int_{-1}^1P_lP_mdu=2\delta_{lm}/(2l+1)\). The radial derivative jump corresponds to surface charge \(\sigma=3\epsilon_0 V_0\cos\theta/a\) in the l=1 example.
### 3.6 Method of images and dipole
Grounded plane z=0, point q at z=d: set virtual −q at z=−d. In z>0, proposed \(\phi=q[(s^2+(z-d)^2)^{-1/2}-(s^2+(z+d)^2)^{-1/2}]/(4\pi\epsilon_0)\) solves the same Poisson source, is zero on plane and decays. Uniqueness establishes solution. At z=0⁺, \(E_z=-qd/[2\pi\epsilon_0(s^2+d^2)^{3/2}]\), so induced σ=ε₀E_z. Integrate \(\int_0^\infty2\pi s\sigma(s)ds=-qd[-1/\sqrt{s^2+d^2}]_0^\infty=-q\).
For localized distribution r≫r', Taylor expand \(1/|\mathbf r-\mathbf r'|=1/r+\mathbf r'\cdot\hat r/r^2+O(r'^2/r^3)\). Define \(Q=\int\rho\,dV\) and \(\mathbf p=\int\mathbf r'\rho\,dV\). Then φ≈(Q/r+p·r̂/r²)/(4πε₀). For a neutral source with nonzero dipole, differentiate \(\phi_d=\mathbf p\cdot\mathbf r/(4\pi\epsilon_0r^3)\) using product rule:
\[\mathbf E_d=\frac{3\hat r(\mathbf p\cdot\hat r)-\mathbf p}{4\pi\epsilon_0r^3}.\tag{14}\]
## 4. Biot–Savart law and applications
### 4.1 Current and the empirical law
Current I=dq/dt. Volume current density J=ρv for charges moving with velocity v (sum over species); flux \(I=\int_S\mathbf J\cdot d\mathbf a\). For steady current in a thin wire, \( \mathbf J dV\to I\,d\boldsymbol\ell'\). The experimentally established magnetostatic Biot–Savart law is
\[d\mathbf B=\frac{\mu_0 I}{4\pi}\frac{d\boldsymbol\ell'\times\mathbf R}{R^3},\quad \mathbf B=\frac{\mu_0}{4\pi}\int\frac{\mathbf J(\mathbf r')\times\mathbf R}{R^3}d^3r'.\tag{15}\]
It is a law for stationary currents, not derivable from electrostatic Coulomb law alone; later sections derive it from the magnetostatic Maxwell system with boundary conditions.
### 4.2 Finite straight wire
Place wire along z from z₁ to z₂, observation point at (s,0,0), current +z. Then \(d\ell'=dz'\hat z,\ \mathbf R=s\hat x-z'\hat z\), giving \(d\ell'\times\mathbf R=s\,dz'\hat y\).
\[B_\varphi=\frac{\mu_0 I}{4\pi}\int_{z_1}^{z_2}\frac{s\,dz'}{(s^2+z'^2)^{3/2}}=\frac{\mu_0I}{4\pi s}\left[\frac{z'}{\sqrt{s^2+z'^2}}\right]_{z_1}^{z_2}.\tag{16}\]
Take z₁→−∞ and z₂→∞, obtain μ₀I/(2πs). A finite straight segment alone cannot sustain a steady current without a return path; (16) is its contribution.
### 4.3 Circular arc and loop
Arc radius a, center observation: \(d\ell=a\,d\varphi\,\hat\varphi'\), R=−a r̂', cross product=a²dφ ẑ. Thus \(B=\mu_0 I\Delta\varphi/(4\pi a)\); full loop center gives μ₀I/(2a).
For axis z, source point a(cosφ,sinφ,0), \(d\ell'=a(-\sin\varphi,\cos\varphi,0)d\varphi\), R=(−a cosφ,−a sinφ,z). Cross product \( (az\cos\varphi,az\sin\varphi,a^2)d\varphi\). First two integrate to zero over [0,2π]; denominator constant:
\[B_z(z)=\frac{\mu_0Ia^2}{2(a^2+z^2)^{3/2}}.\tag{17}\]
Far on axis z≫a, B_z≈μ₀Ia²/(2z³)=μ₀m/(2πz³), m=Iπa².
### 4.4 Finite solenoid on axis
A solenoid of radius a, length L, turns per unit length n, centered at z=0. Slice at z' contains n dz' turns. Use (17) with z→z−z':
\[B_z(z)=\frac{\mu_0nIa^2}{2}\int_{-L/2}^{L/2}\frac{dz'}{[a^2+(z-z')^2]^{3/2}}.\]
Set u=z'−z. Antiderivative \(u/\sqrt{a^2+u^2}\), after a² cancels:
\[B_z(z)=\frac{\mu_0nI}{2}\left[\frac{z+L/2}{\sqrt{a^2+(z+L/2)^2}}-\frac{z-L/2}{\sqrt{a^2+(z-L/2)^2}}\right].\tag{18}\]
At center B=μ₀nI L/(2√(a²+L²/4)), tending to μ₀nI for long solenoid.
## 5. Divergence and curl of magnetic field
### 5.1 Vector potential derived from Biot–Savart
Use \(\nabla(1/R)=-\mathbf R/R^3\). As J(r') independent of r,
\[\nabla\times[\mathbf J(\mathbf r')/R]=\nabla(1/R)\times\mathbf J=\mathbf J\times\mathbf R/R^3.\]
Thus Biot–Savart can be written
\[\mathbf B=\nabla\times\mathbf A,\quad \mathbf A=\frac{\mu_0}{4\pi}\int\frac{\mathbf J(\mathbf r')}{R}d^3r'.\tag{19}\]
Consequently \(\nabla\cdot\mathbf B=0\), using divergence of curl; integrate to obtain zero net B flux through any closed surface. Magnetic field lines have no isolated sources or sinks in classical Maxwell theory; they need not all be closed loops.
### 5.2 Coulomb gauge and curl of B
Steady current requires ∇'·J=0 (derived from charge conservation in §10). Now
\[\nabla\cdot\mathbf A=\frac{\mu_0}{4\pi}\int \mathbf J\cdot\nabla(1/R)d^3r'=-\frac{\mu_0}{4\pi}\int\mathbf J\cdot\nabla'(1/R)d^3r'.\]
Use \(\mathbf J\cdot\nabla'(1/R)=\nabla'\cdot(\mathbf J/R)-(\nabla'\cdot\mathbf J)/R\). For localized J, the surface term at infinity vanishes and the second term zero; ∇·A=0. Also distributional Laplacian gives \(\nabla^2\mathbf A=-\mu_0\mathbf J\). Insert into identity (4):
\[\nabla\times\mathbf B=\nabla(\nabla\cdot\mathbf A)-\nabla^2\mathbf A=\mu_0\mathbf J.\tag{20}\]
This result requires steady current. In current-free regions curl B=0 locally, but a loop enclosing current through an excluded region can still have nonzero circulation. Conversely, given ∇·B=0 and ∇×B=μ₀J with localized steady J and decay at infinity, (19) solves the equations; the difference of two solutions is harmonic, decays and is regular everywhere, so zero.
### 5.3 Gauge freedom and an explicit example
If A' = A+∇χ, then curl A'=B. In magnetostatics choose Coulomb gauge ∇·A=0 by solving ∇²χ=−∇·A with appropriate boundaries. For uniform B, choose \(\mathbf A=\frac12\mathbf B\times\mathbf r\). For B=B₀ẑ, A_x=−B₀y/2, A_y=B₀x/2, so \((\nabla\times A)_z=\partial_xA_y-\partial_yA_x=B_0\). ∇·A=0. A has SI unit T m.
## 6. Ampère's circuital law
By Stokes and (20),
\[\oint_C\mathbf B\cdot d\ell=\mu_0\int_S\mathbf J\cdot d\mathbf a=\mu_0I_{\rm enc}.\tag{21}\]
For steady currents any spanning surface yields same I_enc because ∇·J=0. Right-hand rule sets positive circulation relative to surface normal.
### 6.1 Uniform current cylinder and hollow cylinder
For infinitely long solid wire radius a carrying uniformly distributed I, \(J_z=I/(\pi a^2)\). Circular symmetry gives \(B_\varphi 2\pi s=\mu_0J_z\pi s^2\) for s<a, hence B=μ₀Is/(2πa²). For s>a, full I enclosed, B=μ₀I/(2πs). At surface values agree; no ideal sheet current. For hollow conductor a<s<b with uniform J, I_enc=0 for s<a, \(I(s^2-a^2)/(b^2-a^2)\) for a<s<b, and I outside. Divide μ₀ I_enc by 2πs to obtain piecewise field.
### 6.2 Ideal infinite solenoid and toroid
Infinite ideal solenoid has axial field by symmetry; outside field zero with decay imposed. Rectangular Ampère loop spanning inside/outside has circulation (B_in−B_out)ℓ and nℓ turns piercing surface, so B_in=μ₀nI. Ideal tightly wound toroid with N turns: concentric circular loop in core encloses NI, so \(B_\varphi(s)=\mu_0NI/(2\pi s)\). Inside central hole and outside toroid, net enclosed current zero, and symmetry gives B=0 in ideal continuous-winding approximation. With magnetic material replace vacuum law by H using §9.
## 7. Faraday induction and Lorentz force
### 7.1 Integral and local Faraday law
Faraday's empirical law for a stationary conducting loop says induced emf \(\mathcal E=-d\Phi_B/dt\), \(\Phi_B=\int_S\mathbf B\cdot d\mathbf a\). Lenz sign means induced current opposes the change in flux. For stationary loop, emf per unit charge is circulation of electric field. With fixed surface, derivative commutes with integral. By Stokes:
\[\int_S(\nabla\times\mathbf E+\partial_t\mathbf B)\cdot d\mathbf a=0\Rightarrow\nabla\times\mathbf E=-\partial_t\mathbf B.\tag{22}\]
For time-varying B, E is generally nonconservative. The full electric potential relation is derived by inserting B=∇×A:
\[\nabla\times(\mathbf E+\partial_t\mathbf A)=0\Rightarrow\mathbf E=-\nabla\phi-\partial_t\mathbf A,\tag{23}\]
locally or in simply connected domains. Gauge transformations A→A+∇χ, φ→φ−∂tχ leave E and B invariant.
### 7.2 Moving loop and motional emf
Lorentz force per charge in wire moving with velocity u is E+u×B (ignoring relative drift contribution to tangential force when drift follows wire). Flux derivative for smoothly moving surface with ∇·B=0 is \(d\Phi_B/dt=\int_S\partial_t\mathbf B\cdot d\mathbf a-\oint_C(\mathbf u\times\mathbf B)\cdot d\ell\). The second term follows by adding swept ribbon area \(d\mathbf a=\mathbf u\,dt\times d\ell\), whose flux is \(\mathbf B\cdot(\mathbf u\times d\ell)dt=-(\mathbf u\times\mathbf B)\cdot d\ell\,dt\). Combining with (22):
\[\mathcal E=\oint_C(\mathbf E+\mathbf u\times\mathbf B)\cdot d\ell=-d\Phi_B/dt.\tag{24}\]
Example: a rod length ℓ moves perpendicular to rod and uniform B, along rails, so flux magnitude Bℓx, induced emf magnitude Bℓv, current Bℓv/R. Magnetic drag magnitude IℓB; mechanical input Fv=(Bℓv)²/R equals Joule heating for negligible inductance. This demonstrates energy conservation and Lenz law.
### 7.3 Lorentz force and charged-particle motion
The force law \(\mathbf F=q(\mathbf E+\mathbf v\times\mathbf B)\) is an independent empirical law. For nonrelativistic dynamics, \(dK/dt=m\dot{\mathbf v}\cdot\mathbf v=q\mathbf E\cdot\mathbf v\) because cross product perpendicular to v. Uniform B=Bẑ, E=0: \(\dot v_x=\omega_c v_y,\dot v_y=-\omega_c v_x,\dot v_z=0\), signed ω_c=qB/m. Differentiate first: \(\ddot v_x=-\omega_c^2v_x\). With v_x(0)=v_\perp,v_y(0)=0, obtain \(v_x=v_\perp\cos\omega_ct,\ v_y=-v_\perp\sin\omega_ct\). Integrate:
\[x=x_0+\frac{v_\perp}{\omega_c}\sin\omega_ct,\quad y=y_0+\frac{v_\perp}{\omega_c}(\cos\omega_ct-1),\quad z=z_0+v_\parallel t.\tag{25}\]
Hence circular radius \(r_L=mv_\perp/(|q|B)\), period \(T_c=2\pi m/(|q|B)\), helical pitch \(v_\parallel T_c\) (signed). In crossed uniform E⊥B, \(\mathbf v_d=\mathbf E\times\mathbf B/B^2\) satisfies E+v_d×B=0 by vector triple product; relative motion about drift is cyclotron motion. If E has component parallel B, parallel acceleration qE_parallel/m remains.
### 7.4 Faraday field around changing magnetic flux
Ideal long solenoid of radius a has uniform B(t) inside and negligible outside. Cylindrical symmetry gives E=Eφ(s)φ̂. For s<a, circulation=2πsEφ, flux=πs²B; hence Eφ=−s \dot B/2. For s>a, flux=πa²B, Eφ=−a² \dot B/(2s). Nonzero outside curl-free locally is compatible with nonzero circulation because excluded core is threaded by changing flux.
## 8. Maxwell's modification and vacuum equations
### 8.1 Failure of pre-Maxwell Ampère law
A charging capacitor has wire current I and time-dependent plate charge Q. Pick a closed curve around wire; surface S₁ intersects wire, giving I; surface S₂ bulges through dielectric gap, giving zero conduction current. Old law predicts two values for the same circulation. Also divergence of curl is zero, so naive ∇×B=μ₀J enforces ∇·J=0, contrary to local charge conservation when ∂tρ≠0.
### 8.2 Displacement current
Differentiate Gauss law: \(\nabla\cdot(\epsilon_0\partial_t\mathbf E)=\partial_t\rho\). With continuity ∇·J=−∂tρ, the sum is divergence-free. Maxwell introduces
\[\mathbf J_d=\epsilon_0\partial_t\mathbf E,\quad \nabla\times\mathbf B=\mu_0\mathbf J+\mu_0\epsilon_0\partial_t\mathbf E.\tag{26}\]
Charge conservation motivates this correction; it fixes the necessary divergence but does not alone exclude arbitrary divergence-free additions. Maxwell's equation is the empirically validated local law. In ideal parallel plate capacitor area A, gap vacuum E=Q/(ε₀A), hence \(I_d=\epsilon_0 A\,dE/dt=dQ/dt=I\). Displacement current is not necessarily motion of charges in vacuum, but contributes to curl B.
### 8.3 Maxwell equations in differential and integral forms
In vacuum or microscopic SI with total sources:
\[\begin{aligned}\nabla\cdot\mathbf E&=\rho/\epsilon_0,&\oint_S\mathbf E\cdot d\mathbf a&=Q_{\rm enc}/\epsilon_0,\\\nabla\cdot\mathbf B&=0,&\oint_S\mathbf B\cdot d\mathbf a&=0,\\\nabla\times\mathbf E&=-\partial_t\mathbf B,&\oint_C\mathbf E\cdot d\ell&=-\frac d{dt}\int_S\mathbf B\cdot d\mathbf a,\\\nabla\times\mathbf B&=\mu_0\mathbf J+\mu_0\epsilon_0\partial_t\mathbf E,&\oint_C\mathbf B\cdot d\ell&=\mu_0I+\mu_0\epsilon_0\frac d{dt}\int_S\mathbf E\cdot d\mathbf a.\end{aligned}\tag{27}\]
Integral curl equations here use fixed loops and surfaces. The divergence equations constrain sources and fields; curl equations describe induction and dynamics. The force law supplies interaction with charges. This is the foundation, not a derivation of all empirical Maxwell laws from mathematics.
### 8.4 Optional bridge to Unit II: wave equation
In source-free vacuum ∇·E=∇·B=0. Curl Faraday and substitute Ampère–Maxwell:
\[-\nabla^2\mathbf E=-\partial_t(\nabla\times\mathbf B)=-\mu_0\epsilon_0\partial_t^2\mathbf E.\]
Similarly curl Ampère gives \(\nabla^2\mathbf B=\mu_0\epsilon_0\partial_t^2\mathbf B\). Thus wave speed \(c=1/\sqrt{\mu_0\epsilon_0}\). For plane wave \(E=E_0e^{i(k\cdot r-\omega t)}\), Gauss implies k·E₀=0, Faraday k×E₀=ωB₀ and wave equation ω²=c²k². Detailed propagation belongs to Unit II.
## 9. Maxwell equations in matter and interfaces
### 9.1 Bound charge from polarization
Define polarization P as electric dipole moment per unit volume. A small dipole at r' produces potential \(\mathbf p\cdot\mathbf R/(4\pi\epsilon_0R^3)=\mathbf p\cdot\nabla'(1/R)/(4\pi\epsilon_0)\). Sum dipoles over material region V:
\[\phi_P=\frac1{4\pi\epsilon_0}\int_V\mathbf P\cdot\nabla'(1/R)dV'.\]
Apply product rule \(\mathbf P\cdot\nabla'(1/R)=\nabla'\cdot(\mathbf P/R)-(\nabla'\cdot\mathbf P)/R\), then divergence theorem:
\[\phi_P=\frac1{4\pi\epsilon_0}\left[\oint_{\partial V}\frac{\mathbf P\cdot\hat n}{R}da'+\int_V\frac{-\nabla'\cdot\mathbf P}{R}dV'\right].\tag{28}\]
Compare Coulomb potential: bound volume charge \(\rho_b=-\nabla\cdot\mathbf P\), bound surface charge \(\sigma_b=\mathbf P\cdot\hat n\) with outward material normal. In piecewise materials, distributional divergence automatically includes interface charge; do not count it twice.
### 9.2 Magnetization and bound current
Magnetization M is magnetic dipole moment per volume. A localized magnetic dipole has vector potential \(\mu_0\mathbf m\times\mathbf R/(4\pi R^3)\), obtained from leading nonzero term of current-loop potential (19). Since \(\nabla'(1/R)=\mathbf R/R^3\),
\[\mathbf A_M=\frac{\mu_0}{4\pi}\int_V\mathbf M\times\nabla'(1/R)dV'.\]
Use \(\nabla'\times(\mathbf M/R)=\nabla'(1/R)\times\mathbf M+(\nabla'\times\mathbf M)/R\). Hence integrand equals \((\nabla'\times\mathbf M)/R-\nabla'\times(\mathbf M/R)\). Using \(\int_V\nabla'\times\mathbf F\,dV'=\oint_{\partial V}\hat n\times\mathbf F\,da'\), obtain
\[\mathbf A_M=\frac{\mu_0}{4\pi}\left[\int_V\frac{\nabla'\times\mathbf M}{R}dV'+\oint_{\partial V}\frac{\mathbf M\times\hat n}{R}da'\right].\tag{29}\]
Identify \(\mathbf J_M=\nabla\times\mathbf M\), \(\mathbf K_M=\mathbf M\times\hat n\). Time-varying polarization produces \(\mathbf J_P=\partial_t\mathbf P\): a dipole density changes when its constituent charges move; this current also satisfies \(\partial_t\rho_b+\nabla\cdot\mathbf J_P=0\). Macroscopic bound current is J_b=∂tP+∇×M including interfaces distributionally.
### 9.3 Derive macroscopic Maxwell equations
Write total ρ=ρ_f+ρ_b, total J=J_f+J_b. Gauss gives \(\epsilon_0\nabla\cdot\mathbf E=\rho_f-\nabla\cdot\mathbf P\), so define \(\mathbf D=\epsilon_0\mathbf E+\mathbf P\) and get ∇·D=ρ_f. Ampère–Maxwell gives \(\nabla\times\mathbf B/\mu_0=\mathbf J_f+\nabla\times\mathbf M+\partial_t\mathbf P+\epsilon_0\partial_t\mathbf E\). Define \(\mathbf H=\mathbf B/\mu_0-\mathbf M\), rearrange:
\[\nabla\cdot\mathbf D=\rho_f,\quad\nabla\cdot\mathbf B=0,\quad\nabla\times\mathbf E=-\partial_t\mathbf B,\quad\nabla\times\mathbf H=\mathbf J_f+\partial_t\mathbf D.\tag{30}\]
Integrate each using (2),(3) to get \(\oint D\cdot da=Q_f,\ \oint B\cdot da=0,\ \oint E\cdot d\ell=-d\Phi_B/dt,\ \oint H\cdot d\ell=I_f+d\Phi_D/dt\) for fixed surfaces. D and H are auxiliary macroscopic fields; E and B enter Lorentz force. For linear isotropic homogeneous nondispersive media P=ε₀χ_e E, M=χ_m H, therefore D=εE, B=μH with ε=ε₀(1+χ_e), μ=μ₀(1+χ_m). In anisotropic, nonlinear or dispersive materials these scalar relations need replacement. Ohmic conduction J_f=σ_c E is a separate constitutive model, σ_c measured S/m, not surface charge density.
### 9.4 Derive all four boundary conditions with orientations
Let interface between media 1 and 2 have unit normal n directed from 1 to 2. Assume fields have bounded one-sided limits and no singular sheet magnetic sources. A pillbox of area A and thickness 2h encloses free surface charge σ_f A plus bulk O(h). Flux of D through top is D₂·n A; bottom −D₁·n A; sides O(h). Let h→0. Same argument with B and zero magnetic charge:
\[\hat n\cdot(\mathbf D_2-\mathbf D_1)=\sigma_f,\qquad\hat n\cdot(\mathbf B_2-\mathbf B_1)=0.\tag{31}\]
Take thin rectangle of long side ℓ along tangent t in medium 2, returning along −t in medium 1. Its oriented normal is n×t (check: traversing top along t, then down −n, gives t×(−n)=n×t). Faraday circulation \((E_2-E_1)\cdot t\,\ell\) equals rate of flux through area O(hℓ), vanishing for bounded ∂tB. Ampère–Maxwell circulation similarly equals free sheet current flux \(\mathbf K_f\cdot(\hat n\times\hat t)\ell\) plus O(hℓ). Thus for every t,
\[(\mathbf H_2-\mathbf H_1)\cdot\hat t=\mathbf K_f\cdot(\hat n\times\hat t)=\hat t\cdot(\mathbf K_f\times\hat n).\]
Cross with n; since K is tangential, n×(K×n)=K. Consequently
\[\hat n\times(\mathbf E_2-\mathbf E_1)=0,\qquad\hat n\times(\mathbf H_2-\mathbf H_1)=\mathbf K_f.\tag{32}\]
If σ_f=K_f=0, D_n, B_n, E_t, H_t continuous; E_n and B_t may jump due to differing material parameters. Electrostatic perfect conductor: E_inside=0, outside E_t=0; in vacuum E_n=σ_total/ε₀. For finite conductivity and time-dependent fields do not assume E_inside=0.
### 9.5 Applications: dielectric interface and layered capacitor
No free surface charge, scalar ε₁,ε₂: ε₁ E₁n=ε₂ E₂n, E₁t=E₂t. If θ measured from normal, \(\tan\theta_2=(\epsilon_2/\epsilon_1)\tan\theta_1\). For parallel plates of area A with two dielectric slabs thickness d₁,d₂ and negligible fringing, D=Q/A normal throughout. Fields E_i=D/ε_i. Voltage \(V=(Q/A)(d_1/\epsilon_1+d_2/\epsilon_2)\). Thus
\[C=\frac{A}{d_1/\epsilon_1+d_2/\epsilon_2}.\tag{33}\]
## 10. Continuity equation and consequences
### 10.1 Integral charge conservation to local form
For any fixed volume V, \(Q_V(t)=\int_V\rho\,dV\). Charge leaving through boundary per unit time is \(\oint_{\partial V}\mathbf J\cdot d\mathbf a\). If charge is locally conserved, \(dQ_V/dt=-\oint J\cdot da\). Using divergence theorem and fixed volume:
\[\int_V(\partial_t\rho+\nabla\cdot\mathbf J)dV=0.\]
Since V arbitrary,
\[\boxed{\partial_t\rho+\nabla\cdot\mathbf J=0}.\tag{34}\]
Steady state means ∂tρ=0, hence ∇·J=0, not J=0. Integrate over all space with vanishing outward flux to get total charge constant. Charge conservation is also a consistency consequence of Maxwell: divergence of (26) gives \(0=\mu_0\nabla\cdot J+\mu_0\epsilon_0\partial_t(\nabla\cdot E)=\mu_0(\nabla\cdot J+\partial_t\rho)\).
### 10.2 Surface conservation and charge relaxation
For a fixed interface with surface charge σ and tangential sheet current K, pillbox integration of continuity, including tangential current leaving its perimeter, gives
\[\partial_t\sigma+\nabla_s\cdot\mathbf K+\hat n\cdot(\mathbf J_2-\mathbf J_1)=0.\tag{35}\]
If a current enters from medium 1 but none leaves into medium 2 and sheet divergence zero, σ increases. In uniform ohmic medium with permittivity ε and conductivity σ_c, ∇·D=ρ_f and J_f=σ_c E imply ∇·J_f=(σ_c/ε)ρ_f. Thus \(\partial_t\rho_f=-(\sigma_c/\epsilon)\rho_f\), solution \(\rho_f(t)=\rho_f(0)e^{-t/\tau}\) with \(\tau=\epsilon/\sigma_c\). This bulk relaxation assumes constant parameters, no external volume source and local Ohm law; interfaces can retain charge. Free-charge continuity follows directly from (30).
## 11. Worked problems: analytical solution manual
### Problem 1 — Infinite line potential
Line λ, find potential difference from s₀ to s. Use Gauss E_s=λ/(2πε₀s). Integrate: \(\phi(s)-\phi(s_0)=-\int_{s_0}^s E_s ds'=-\lambda\ln(s/s_0)/(2\pi\epsilon_0)\). Cannot choose zero at infinity. For λ>0 the potential decreases outward.
### Problem 2 — Spherical capacitor
Concentric conducting shells radii a<b carry ±Q. Gauss E=Q/(4πε₀r²) between. Potential difference inner minus outer \(V=\int_a^b E dr=Q(1/a-1/b)/(4\pi\epsilon_0)\). Therefore \(C=4\pi\epsilon_0ab/(b-a)\). For b→∞, isolated sphere C=4πε₀a. With a=0.01 m,b=0.02 m, C≈2.23 pF.
### Problem 3 — Solve a nonuniform spherical source
ρ(r)=ρ₀r/a for r<a. Integrate Q_enc=4πρ₀r⁴/(4a)=πρ₀r⁴/a. Gauss gives E_in=ρ₀r²/(4ε₀a), E_out=ρ₀a³/(4ε₀r²). Integrate outside from infinity φ(a)=ρ₀a²/(4ε₀); integrate inside from a to r: φ(r)=ρ₀a²/(4ε₀)+ρ₀(a³−r³)/(12ε₀a)=ρ₀(4a³−r³)/(12ε₀a). Check both fields agree at a.
### Problem 4 — Grounded conducting plane force
Point q at z=d. Use image −q at −d. Coulomb force \(\mathbf F=-q^2\hat z/(16\pi\epsilon_0d^2)\). Work required to remove from d to infinity: \(\int_d^\infty q^2/(16\pi\epsilon_0z^2)dz=q^2/(16\pi\epsilon_0d)\). Therefore electrostatic interaction energy is negative of this; do not use full q times image potential, which double-counts induced charge energy.
### Problem 5 — Field of finite wire
Segment z=−a to +a at transverse distance s. Apply (16): \(B=\mu_0Ia/(2\pi s\sqrt{s^2+a^2})\). At a=s, B=μ₀I/(2πs√2). Infinite limit yields standard wire result.
### Problem 6 — Helmholtz pair
Two identical circular coils radius a with N turns each and equal I, axes aligned, centers ±a/2. At midpoint each contributes \(\mu_0NIa^2/[2(a^2+a^2/4)^{3/2}]\). Add: \(B_0=(4/5)^{3/2}\mu_0NI/a\). Differentiate \(f(z)=(a^2+z^2)^{-3/2}\) twice: \(f''=3(4z^2-a^2)/(a^2+z^2)^{7/2}\). At z=±a/2, both second derivatives vanish; odd derivatives cancel by symmetry, yielding locally uniform field to second order.
### Problem 7 — Coaxial cable
Inner solid wire radius a carries +I uniform; outer thin shell radius b carries −I. For s<a, B=μ₀Is/(2πa²); a<s<b, B=μ₀I/(2πs); s>b, B=0. At b, jump B_out−B_in=−μ₀I/(2πb) φ̂ is consistent with sheet K=−I/(2πb) ẑ and n=ŝ: n×(B_out−B_in)/μ₀=K.
### Problem 8 — Proton cyclotron
Proton m=1.673×10⁻²⁷ kg, q=1.602×10⁻¹⁹ C, B=0.5 T, v⊥=10⁵ m/s, v∥=2×10⁵ m/s. ω=|q|B/m≈4.79×10⁷ rad/s; r=v⊥/ω≈2.09 mm; T=2π/ω≈1.31×10⁻⁷ s; pitch≈2.63 cm. Speed and kinetic energy constant.
### Problem 9 — Induced electric field
Long solenoid a=0.10 m, B increasing at 2 T/s. At s=0.05 m, Eφ=−s\dot B/2=−0.05 V/m. At s=0.20 m, Eφ=−a²\dot B/(2s)=−0.05 V/m. Negative means clockwise seen from +z; the induced field exists without a conducting loop.
### Problem 10 — Charging capacitor
Vacuum plate radius a=0.10 m, wire current 2 A. At s=0.05 m in gap, E=Q/(ε₀πa²), I_d=I s²/a²=0.5 A. Ampère–Maxwell B=μ₀I_d/(2πs)=2.0×10⁻⁶ T. At s=a, B=4.0×10⁻⁶ T. At s>a, idealized negligible fringing yields μ₀I/(2πs).
### Problem 11 — Dielectric refraction
ε₂=4ε₁, no free surface charge, E₁=10 V/m at 30° to normal. E₁n=5√3≈8.66, E₁t=5. E₂n=2.165, E₂t=5 V/m. Magnitude √(2.165²+5²)≈5.45 V/m, angle arctan(5/2.165)≈66.6°.
### Problem 12 — Polarized sphere
Sphere radius a with uniform P=P₀ẑ. Inside ∇·P=0, surface σ_b=P₀cosθ. Solve Laplace using l=1: φ_in=Arcosθ, φ_out=Bcosθ/r². Continuity at a yields B=Aa³. Derivative jump E_out,n−E_in,n=3A cosθ=σ_b/ε₀, so A=P₀/(3ε₀). Inside E=−P/(3ε₀); outside dipole moment \(p=(4\pi a^3/3)P_0\hat z\). Net bound charge zero by angular integral.
### Problem 13 — Check continuity
Given \(\rho(x,t)=\rho_0 e^{-\gamma t}\cos kx\), seek \(J_x=A(t)\sin kx\). ∂tρ=−γρ₀e^(−γt)cos kx; ∂xJ=kA cos kx. Thus A=γρ₀e^(−γt)/k for k≠0; add any x-independent J_x(t) without changing continuity.
### Problem 14 — Charge relaxation
For material ε=4ε₀ and σ_c=2×10⁻⁸ S/m, τ=ε/σ_c≈1.77×10⁻³ s. After 5τ, fraction e⁻⁵≈0.00674 remains. The calculation assumes uniform linear parameters and no imposed source.
## 12. Formula and conceptual revision sheet
| Electrostatics | \(\mathbf E=-\nabla\phi;\ \nabla\cdot E=\rho/\epsilon_0;\ \nabla^2\phi=-\rho/\epsilon_0\) |
| Magnetostatics | \(\mathbf B=\nabla\times A;\ \nabla\cdot B=0;\ \nabla\times B=\mu_0J\) |
| Induction | \(\nabla\times E=-\partial_t B;\ \mathcal E=-d\Phi_B/dt\) |
| Force | \(\mathbf F=q(E+v\times B);\ \omega_c=|q|B/m\) (magnitude) |
| Maxwell correction | \(\nabla\times B=\mu_0(J+\epsilon_0\partial_t E)\) |
| Matter | \(D=\epsilon_0E+P;\ H=B/\mu_0-M;\ \nabla\cdot D=\rho_f;\ \nabla\times H=J_f+\partial_tD\) |
| Interfaces | \(n\cdot[D]=\sigma_f;\ n\cdot[B]=0;\ n\times[E]=0;\ n\times[H]=K_f\) |
| Conservation | \(\partial_t\rho+\nabla\cdot J=0;\ \tau=\epsilon/\sigma_c\) under uniform Ohm model |
Notation: [F]=F₂−F₁. Units: E V/m; φ V; B T; A T·m; J A/m²; ρ C/m³; D and P C/m²; H and M A/m; K A/m; ε F/m; μ H/m. Check whether field is static, steady-current, time-varying or macroscopic before selecting equations. Verify limiting cases and surface orientation. Gauss and Ampère integrals require symmetry to solve for field magnitude directly; integral and differential forms are equivalent under smoothness/distributional assumptions.
## 13. Original Unit I mock examination — 60 marks / 120 minutes
Attempt all six questions (10 marks each) before opening answers. This is an independent practice paper, not an official SRMIST pattern.
? Q1. Prove Gauss law from Coulomb law using signed solid angle. Derive differential form and explain the delta function at a point charge. Find E and φ inside and outside a uniformly charged sphere.
! Solid angle dΩ=n·R̂ da/R² gives point flux q/ε₀ if enclosed and zero otherwise; superpose. Divergence theorem with arbitrary volume gives ∇·E=ρ/ε₀. At r≠0 divergence of r̂/r² zero but small sphere flux 4π; test function calculation in §2.3 gives delta identity. Inside Q_enc=4πρr³/3, E=ρr/(3ε₀), outside E=ρa³/(3ε₀r²). Integrate outside from infinity and match φ(a): φ_in=ρ(3a²−r²)/(6ε₀), φ_out=ρa³/(3ε₀r).
? Q2. Derive Poisson equation, prove uniqueness with Dirichlet boundary conditions, and solve spherical Laplace problem φ(a,θ)=V₀cosθ with regular interior and decaying exterior.
! Substitute E=−∇φ into Gauss. Difference w of solutions is harmonic and zero at boundary. Integrate ∇·(w∇w) to obtain ∫|∇w|²=0, thus w=0. Separate r and θ; radial powers r^l,r^−l−1, regular angular P_l. Boundary excites only l=1. Interior φ=V₀(r/a)cosθ, exterior φ=V₀(a/r)²cosθ. Match at a and calculate σ=3ε₀V₀cosθ/a.
? Q3. Derive on-axis field of a circular loop from Biot–Savart. Derive vector potential, divergence and curl of B for steady localized currents.
! Parametrize loop r'=(a cosφ,a sinφ,0), dℓ'=a(−sinφ,cosφ,0)dφ. Cross with R=(−a cosφ,−a sinφ,z) gives (az cosφ,az sinφ,a²)dφ. Integrate transverse terms to zero and axial to 2πa². Obtain (17). Use ∇(1/R)=−R/R³ to identify curl A. Divergence of curl zero. Integration by parts and ∇'·J=0 yield ∇·A=0; distributional Laplacian yields ∇²A=−μ₀J, hence curl B=μ₀J.
? Q4. Derive differential Faraday law and cyclotron motion. For a rod of length 0.5 m moving at 3 m/s perpendicular to B=0.4 T, find motional emf and current for R=2 Ω.
! Fixed loop emf equals −dΦ_B/dt. Stokes for arbitrary surface gives curl E=−∂tB. Lorentz force in uniform B gives dot v_x=ωv_y,dot v_y=−ωv_x; solve harmonic equation, integrate to circle radius v⊥/|ω| with ω=qB/m; magnetic work zero. Rod emf magnitude Bℓv=0.6 V, current 0.3 A, drag 0.06 N and power 0.18 W.
? Q5. Explain Maxwell correction using a charging capacitor. Derive all macroscopic equations from bound charges and currents, stating constitutive assumptions.
! Old law inconsistent across spanning surfaces. Continuity and Gauss imply divergence-free J+ε₀∂tE, Maxwell's correction. Ideal capacitor displacement current ε₀ A dE/dt=I. P dipole integral yields ρ_b=−∇·P; M dipole integral yields ∇×M; changing P gives ∂tP. Insert in microscopic equations, define D=ε₀E+P,H=B/μ₀−M, get (30). D=εE,B=μH only for suitable linear isotropic media.
? Q6. Derive all four interface conditions and continuity equation. In two dielectrics ε₂=2ε₁, σ_f=0, E₁n=8 and E₁t=6 V/m, find E₂. If a material has ε=3ε₀ and conductivity 10⁻⁶ S/m, find relaxation time.
! Pillbox yields D_n jump σ_f and B_n continuous; shrinking rectangle yields E_t continuous and n×[H]=K_f. Apply D₂n=D₁n: E₂n=4, E₂t=6 V/m, magnitude √52≈7.21 V/m. Integrate charge flux over fixed volume and use divergence theorem to get continuity. Uniform Ohm law gives ∂tρ=−σ_cρ/ε and τ=ε/σ_c≈2.66×10⁻⁵ s.
## 14. Practice, laboratory demonstrations and reference reading
SO-4–5: Plot field and potential of a charged sphere; use central differences to check E=−dφ/dr away from boundaries. Compute finite-loop Biot–Savart integral by trapezoidal quadrature and compare (17); double grid size and report error. SO-9–10: Plot B(s) of a thick current wire, verify integral circulation, and simulate cyclotron trajectory by analytic solution (25) and numerical integration, comparing speed error. SO-14–15: Compute displacement current in a charging capacitor, check continuity residual for a prescribed ρ and J, and calculate dielectric interface jumps. Record method, units, parameters, analytical benchmark, convergence/error, and physical interpretation. These are proposed computational practice tasks, not claims of performed university experiments.
### Additional derivation exercises
1. Solve Laplace equation in cylindrical annulus a<s<b with potentials V₀ and 0. Check logarithmic solution and field. Answer: φ=V₀ ln(b/s)/ln(b/a), E_s=V₀/[s ln(b/a)].
2. Obtain magnetic field of a circular arc plus radial segments at its center. Answer: radial segments have dℓ×R=0, arc gives μ₀IΔφ/(4πa).
3. Derive the magnetic field of a uniform sheet current K using reflection symmetry and Ampère rectangle. Answer: above/below magnitudes μ₀K/2, opposite directions, orientation fixed by n×[B]=μ₀K.
4. Derive energy-independent cyclotron angular frequency in nonrelativistic dynamics and explain why relativistic mass-energy changes it. Answer: |q|B/m from (25); relativistic momentum p=γmv gives frequency |q|B/(γm) for constant speed.
5. Show that the divergence constraints are preserved by Maxwell evolution if initially satisfied and sources obey continuity. Answer: ∂t∇·B=−∇·curl E=0; ∂t(∇·E−ρ/ε₀)=−(∇·J+∂tρ)/ε₀=0.
### Reading guide and source boundary
Curriculum alignment: SRMIST MSc Applied Physics with Specialization in Quantum Technology, Regulations 2025, AY 2026–27, pp. 29–31. Sections 2–3 cover SO-1/2; §4 SO-3; §5 SO-6/7; §6 SO-7; §7 SO-8; §8 SO-11; §9 SO-12; §10 SO-13; §11–14 practice outcomes. Original explanatory derivations, exercises and optional mathematical extensions are authored for this archive. Recommended texts: D. J. Griffiths, Introduction to Electrodynamics, 4th ed., chapters on vector analysis, electrostatics, potentials, electric fields in matter, magnetostatics, magnetic fields in matter, and electrodynamics; J. D. Jackson, Classical Electrodynamics, 3rd ed., electrostatics and magnetostatics chapters. Electromagnetic wave propagation beyond the brief bridge is reserved for Unit II.
