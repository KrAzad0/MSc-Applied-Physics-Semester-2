PAP25D01J · Elective A · 4 credits · UNIT I · 15 HOURS
# Quantum Information and Computation
Foundations of Quantum Information · Curriculum pages 38–40 · First-edition study notes

Abstract. A curriculum-aligned Unit I study chapter with definitions, derivations or applied frameworks, worked examples, practice and an original mock assessment. Later units are reserved for future coursework.

## 1. Unit I syllabus & mastery checklist



-  Qubit state vectors
-  Bloch sphere
-  Density matrices
-  Qubit visualization practice
-  Quantum postulates
-  Projective and generalized measurements
-  Unitary evolution
-  Measurement problems
-  Schrödinger equation in qubit notation
-  Shannon and von Neumann entropy
-  Quantum distinguishability and information–physics link
-  Entropy and distinguishability computation

## 2. Lecture notes and derivations


### 1. State vectors and Bloch sphere

A pure qubit is a unit vector in C²: $|\psi\rangle=\alpha|0\rangle+\beta|1\rangle$, |α|²+|β|²=1. Global phase is unobservable; choose α real nonnegative and write $|\psi\rangle=\cos(\theta/2)|0\rangle+e^{i\phi}\sin(\theta/2)|1\rangle$. Compute expectation of Pauli matrices X,Y,Z to obtain r=(sinθ cosφ,sinθ sinφ,cosθ). This is the Bloch sphere; antipodes are orthogonal states. X swaps basis vectors, Z changes relative sign, Y combines both with i phases.




### 2. Density operators

For statistical mixture $\rho=\sum_i p_i|\psi_i\rangle\langle\psi_i|$, Hermitian, positive and trace 1. Pauli matrices with I form a basis: $\rho=(I+\mathbf r\cdot\boldsymbol\sigma)/2$, r_i=Tr(ρσ_i). Using (r·σ)²=|r|²I, eigenvalues (1±|r|)/2, so positivity requires |r|≤1. Trρ²=(1+|r|²)/2 equals 1 iff pure; maximally mixed I/2 has r=0. A mixture and coherent superposition differ in off-diagonal entries.




### 3. Postulates and measurement

States are normalized rays (or density operators); observables are Hermitian; composite Hilbert spaces are tensor products; isolated evolution is unitary. A projective measurement A=ΣaP_a gives p_a=Tr(P_aρ) and updated ρ_a=P_aρP_a/p_a. General instruments use operators M_m with ΣM_m†M_m=I. Then E_m=M_m†M_m form a POVM, p_m=Tr(E_mρ), ρ_m=M_mρM_m†/p_m for one Kraus operator per outcome. POVM specifies probabilities but not unique state updates. For example E_±=(I±ηZ)/2, 0≤η≤1, describes an unsharp Z measurement; choose M_±=√E_±. η=1 recovers projective measurement.




### 4. Evolution and Schrödinger equation

For Hermitian H, $i\hbar\partial_t|\psi\rangle=H|\psi\rangle$. Time-independent H integrates to U=e^{−iHt/ℏ}; U†U=I. Density evolution ρ(t)=Uρ(0)U† differentiates to $i\hbar\dot\rho=[H,\rho]$. For H=ℏωZ/2, using Z²=I, $U=I\cos(\omega t/2)-iZ\sin(\omega t/2)$. Starting |+⟩, relative phase grows ωt; Bloch vector rotates about z. With H=ℏΩX/2 starting |0⟩, p₁=sin²(Ωt/2). Norm conservation follows from Hermiticity by differentiating ⟨ψ|ψ⟩.




### 5. Entropy and distinguishability

Shannon entropy H(p)=−Σp log₂p measures classical uncertainty. Von Neumann entropy $S(\rho)=-\mathrm{Tr}(\rho\log_2\rho)=-\sum_i\lambda_i\log_2\lambda_i$, 0log0=0. Pure state S=0; I/2 S=1 bit. Measuring |+⟩ in Z gives one bit of outcome entropy even though its quantum entropy is zero. Trace distance $D(\rho,\sigma)=\tfrac12\mathrm{Tr}|\rho-\sigma|$ gives maximum probability difference over effects; for equiprobable binary discrimination optimal success is (1+D)/2. For pure states, diagonalize ρ−σ on their span: eigenvalues ±√(1−|⟨ψ|φ⟩|²), giving D=√(1−overlap²). Orthogonal states perfectly distinguishable, nonorthogonal not. Information erasure of one unbiased classical bit at temperature T has minimum heat k_BT ln2 under ideal Landauer assumptions; this connects information and thermodynamics.




### Computational practice

Construct |ψ⟩ for θ,φ; calculate density, Pauli expectations and entropy via eigenvalues. Sweep θ from 0 to π and validate r²=1. For ρ=(I+pZ)/2, plot entropy for −1≤p≤1; check symmetry and S(0)=1. Compare Z projective measurement with η=0.5 POVM. See lab/qubit.py.




### Formula sheet


$
\rho=(I+r\cdot\sigma)/2,\quad p_m=\operatorname{Tr}(E_m\rho),\quad U=e^{-iHt/\hbar},\quad S=-\sum\lambda_i\log_2\lambda_i.
$


Source: qubit.py



## 3. Worked examples and assignment


### Worked 1 — Qubit

ψ=(√3/2, i/2) gives θ=π/3, φ=π/2. Z probabilities 3/4 and 1/4; r=(0,√3/2,1/2). Density off-diagonal ρ₀₁=−i√3/4.




### Worked 2 — Mixed state

ρ=0.8|0⟩⟨0|+0.2|1⟩⟨1| gives purity 0.64+0.04=0.68, entropy −0.8log₂0.8−0.2log₂0.2≈0.722 bits.




### Worked 3 — Distinguishability

For |0⟩ and |+⟩, squared overlap=1/2; D=1/√2. Optimal success=(1+1/√2)/2≈0.8536, higher than Z measurement success 0.75.




### Assignment

Derive the Bloch vector of a mixed ensemble; compute weak Z measurement probabilities and conditional states; simulate Rabi oscillation.



## 4. Original mock assessment
Practice only — not an official exam pattern. Attempt before revealing solutions.



### Mock test (30 marks · 45 min)

1. Define a qubit and explain global vs relative phase. (5)


2. Derive density matrix eigenvalues and purity in Bloch representation. (8)


3. Derive unitary evolution for H=ℏΩX/2 starting |0⟩. (10)


4. Compare projective measurements and POVMs; find entropy of I/2 and |+⟩. (7)



**Reveal answer key and marking guidance**

1. Normalized complex vector; multiplying all components by the same phase changes no probability, relative phase affects interference.


2. (r·σ)²=|r|²I; λ±=(1±|r|)/2, purity=(1+|r|²)/2.


3. X²=I, U=cos(Ωt/2)I−i sin(Ωt/2)X, giving ψ=cos(Ωt/2)|0⟩−i sin(Ωt/2)|1⟩, p₁=sin²(Ωt/2).


4. Orthogonal idempotent projectors versus positive effects summing to I; entropy 1 and 0 bit respectively.



## 5. Semester roadmap

Unit | Topic | Status | 
Unit 2 | Entanglement and Composite Systems | Planned — notes not yet written | 
Unit 3 | The Circuit Model and Universality | Planned — notes not yet written | 
Unit 4 | Perturbative Dynamics in Quantum Hardware | Planned — notes not yet written | 
Unit 5 | Algorithms and Models | Planned — notes not yet written | 

## 6. References & source
Curriculum: SRMIST, M.Sc. Applied Physics with Specialization in Quantum Technology, Regulations 2025, 2026–27, pp. 38–40. Study references (not quotations): Nielsen & Chuang, Quantum Computation and Quantum Information; Preskill, Quantum Information lecture notes.

Plain-text notes source · All courses


# Advanced Unit I manuscript — Edition 02

## A. State vectors, rays and Bloch sphere
A qubit is a normalized ray in complex Hilbert space \(\mathbb C^2\): \(|\psi\rangle=\alpha|0\rangle+\beta|1\rangle\), \(|\alpha|^2+|\beta|^2=1\). Multiplication by global phase leaves all Born probabilities invariant. Choose α real nonnegative by global phase (if α=0 choose any representative). Then \(\alpha=\cos(\theta/2),\ \beta=e^{i\phi}\sin(\theta/2)\), with θ∈[0,π]. Pauli matrices
\[X=\begin{pmatrix}0&1\\1&0\end{pmatrix},\ Y=\begin{pmatrix}0&-i\\i&0\end{pmatrix},\ Z=\begin{pmatrix}1&0\\0&-1\end{pmatrix}.\]
Using r_i=⟨ψ|σ_i|ψ⟩, get \(r_x=2\Re(\alpha^*\beta),\ r_y=2\Im(\alpha^*\beta),\ r_z=|\alpha|^2-|\beta|^2\). Therefore r=(sinθcosφ,sinθsinφ,cosθ), |r|=1. Opposite Bloch vectors correspond to orthogonal pure states. For two pure states \(|\langle\psi|\varphi\rangle|^2=(1+\mathbf r_\psi\cdot\mathbf r_\varphi)/2\).
## B. Density operators: representation and positivity
An ensemble \(\{p_i,|\psi_i\rangle\}\) gives \(\rho=\sum_i p_i|\psi_i\rangle\langle\psi_i|\) with p_i≥0 and sum 1. It is Hermitian, positive semidefinite and trace one. Conversely any such operator has spectral decomposition into a probabilistic mixture. Expectations are Tr(ρA). Since I,X,Y,Z are orthogonal under Hilbert–Schmidt trace, \(\rho=(I+\mathbf r\cdot\boldsymbol\sigma)/2\). Use Pauli algebra \(\sigma_i\sigma_j=\delta_{ij}I+i\epsilon_{ijk}\sigma_k\); hence \((\mathbf r\cdot\boldsymbol\sigma)^2=|\mathbf r|^2I\) and eigenvalues \(\lambda_\pm=(1\pm|\mathbf r|)/2\). Positivity iff |r|≤1, purity \(\mathrm{Tr}\rho^2=(1+|\mathbf r|^2)/2\). Pure iff ρ²=ρ iff |r|=1. Mixed ensembles are not unique: I/2 is equally weighted mixture of either Z eigenstates or X eigenstates; no measurement on this qubit can distinguish the preparations.
## C. Quantum postulates and projective measurements
State space is Hilbert space; observables are self-adjoint operators; closed-system evolution is unitary; composite systems use tensor products. For projective observable \(A=\sum_a aP_a\), the spectral projectors satisfy \(P_aP_b=\delta_{ab}P_a,\sum_aP_a=I\). Born probability \(p_a=\mathrm{Tr}(\rho P_a)\). For ideal Lüders measurement with p_a>0, \(\rho_a=P_a\rho P_a/p_a\), giving repeatability; discarding outcomes yields \(\sum_aP_a\rho P_a\). Variance \(\Delta A^2=\mathrm{Tr}(\rho A^2)-(\mathrm{Tr}\rho A)^2\). Measurement along unit n: \(P_\pm=(I\pm\mathbf n\cdot\boldsymbol\sigma)/2\). Trace Pauli products give \(p_\pm=(1\pm\mathbf r\cdot\mathbf n)/2\). A nonselective Z measurement sets off-diagonals to zero, preserving r_z and removing transverse coherence.
## D. Generalized measurements, POVM and instrument
Measurement operators M_{a\mu} satisfy \(\sum_{a,\mu}M_{a\mu}^\dagger M_{a\mu}=I\). Define effects \(E_a=\sum_\mu M_{a\mu}^\dagger M_{a\mu}\), positive and summing to I. Then p_a=Tr(ρE_a), and \(\rho_a=\sum_\mu M_{a\mu}\rho M_{a\mu}^\dagger/p_a\). POVM specifies probabilities but not unique post-measurement states: M_a=√E_a and U_a√E_a yield same effects. For unsharp Z measurement \(E_\pm=(I\pm\eta Z)/2,\ 0\le\eta\le1\). At η=0 outcomes independent of state; η=1 recovers PVM. For Lüders square-root instrument, M_+=diag(√((1+η)/2),√((1−η)/2)), M_− swaps entries. Nonselective map preserves populations and multiplies off-diagonal entries by √(1−η²). This explicitly shows tunable information–disturbance for this instrument, not a universal equality for arbitrary measurements.
## E. Unitary dynamics and Schrödinger equation
Closed-system time evolution satisfies \(i\hbar\partial_t|\psi\rangle=H|\psi\rangle\). For time-independent Hermitian H, spectral calculus gives \(U(t)=e^{-iHt/\hbar}\), \(U^\dagger U=I\). For time-dependent noncommuting H(t), use time ordering rather than a simple exponential of its integral. Any qubit Hamiltonian has \(H=h_0 I+\hbar\boldsymbol\Omega\cdot\boldsymbol\sigma/2\). Drop h₀ as global phase. From Pauli identity, powers of \(\hat{\boldsymbol\Omega}\cdot\boldsymbol\sigma\) alternate I and itself; separate even/odd exponential terms:
\[U=\cos(\Omega t/2)I-i\sin(\Omega t/2)\hat{\boldsymbol\Omega}\cdot\boldsymbol\sigma.\]
It rotates the Bloch vector by Ωt about Ω̂. Density evolution \(\rho(t)=U\rho(0)U^\dagger\) yields \(i\hbar\dot\rho=[H,\rho]\). Insert Bloch expansion and Pauli commutator \([\sigma_i,\sigma_j]=2i\epsilon_{ijk}\sigma_k\), obtaining \(\dot{\mathbf r}=\boldsymbol\Omega\times\mathbf r\). Constant Hamiltonian preserves norm, spectrum, purity and von Neumann entropy. For H=ℏΩX/2 and |0⟩, state is cos(Ωt/2)|0⟩−i sin(Ωt/2)|1⟩.
## F. Shannon and von Neumann entropy
Shannon entropy in bits \(H(p)=-\sum_ip_i\log_2p_i\) with 0log0=0. For independent variables, probabilities factor and log turns products into sums, so entropies add. For binary distribution p,1−p, derivative \(\log_2[(1-p)/p]\) and second derivative \(-1/[p(1-p)\ln2]\) show maximum 1 bit at p=1/2. Von Neumann entropy \(S(\rho)=-\mathrm{Tr}(\rho\log_2\rho)=-\sum_j\lambda_j\log_2\lambda_j\); depends only on eigenvalues, not arbitrary ensemble decomposition. For qubit, \(S=h_2((1+|\mathbf r|)/2)\). Pure state S=0 even if measuring it in another basis gives random outcomes. For maximally mixed state S=1. Relative entropy \(D(\rho\Vert\sigma)=\mathrm{Tr}[\rho(\log_2\rho-\log_2\sigma)]\ge0\) if support of ρ lies in that of σ (otherwise infinity). For d-dimensional state use σ=I/d to get S≤log₂d; positivity also follows directly from eigenvalues. In thermodynamics, canonical state \(e^{-\beta H}/Z\) has entropy in J/K \(S_{\rm th}=-k_B\mathrm{Tr}\rho\ln\rho=k_B(\ln Z+\beta U)\). Information erasure of an unbiased classical bit in a bath at T requires at least k_BT ln2 heat into bath in ideal isothermal reset under standard Landauer assumptions; not a universal energy cost for all quantum gates.
## G. Distinguishability and optimal binary discrimination
Define trace distance \(D(\rho,\sigma)=\tfrac12\|\rho-\sigma\|_1\). For qubits, difference=(r−s)·σ/2 has eigenvalues ±|r−s|/2; therefore D=|r−s|/2. Squared fidelity convention \(F=(\mathrm{Tr}\sqrt{\sqrt\rho\,\sigma\sqrt\rho})^2\), pure-state F=|⟨ψ|φ⟩|². For pure states D=√(1−F), using dot-product relation A. For equal priors, decision POVM E,I−E has success probability \(p_s=\tfrac12[\mathrm{Tr}(E\rho)+\mathrm{Tr}((I-E)\sigma)]=\tfrac12[1+\mathrm{Tr}(E(\rho-\sigma))]\). Maximize over 0≤E≤I by diagonalizing Δ=ρ−σ and choosing E projector onto positive eigenspace; because TrΔ=0, sum of positive eigenvalues is D. Thus \(p_s^{\max}=(1+D)/2\). Orthogonal states D=1, identical D=0; nonorthogonal cannot be perfectly distinguished in one shot. More generally, with priors p,1−p, use Δ=pρ−(1−p)σ and \(p_s^{\max}=(1+\|\Delta\|_1)/2\).
## H. Worked problems
### H1. State and Bloch vector
\(|\psi\rangle=\sqrt3|0\rangle/2+i|1\rangle/2\). Normalized, r=(0,√3/2,1/2), density matrix entries 3/4,−i√3/4,i√3/4,1/4. Z outcomes 3/4,1/4, Y outcomes (1±√3/2)/2. Pure entropy zero despite nonzero outcome entropy.
### H2. Mixture
ρ=0.6|0⟩⟨0|+0.4|+⟩⟨+| gives matrix [[0.8,0.2],[0.2,0.2]], r=(0.4,0,0.6), magnitude √0.52≈0.7211. Eigenvalues (1±√0.52)/2≈0.8606,0.1394; purity 0.76 and entropy ≈0.583 bits.
### H3. Generalized measurement
Take |+⟩, η=0.6. Both unsharp-Z outcomes have p=1/2. For + outcome the normalized vector is √0.8|0⟩+√0.2|1⟩. Conditional r=(0.8,0,0.6); ignoring outcomes r=(0.8,0,0), purity 0.82. The result depends on the square-root instrument.
### H4. Rotation
H=ℏΩY/2, initial |0⟩. U acting gives cos(Ωt/2)|0⟩+sin(Ωt/2)|1⟩. For Ωt=π/2 state |+⟩; Z probabilities 1/2 each. For Ωt=π state |1⟩.
### H5. Helstrom bound
States |0⟩ and |+⟩, equal priors. F=1/2, D=1/√2; optimal success (1+1/√2)/2≈0.8536. Measurement axis parallel to r₀−r₊=(−1,0,1) gives this bound. Computational basis alone gives success 3/4.
## I. Computational practice — reproducible steps
1. Generate θ on [0,π] and φ on [0,2π), build ψ and r. Assert normalization and unit sphere to 10⁻¹² for double precision. Plot r components; compare against formula A. 2. Generate mixed states by convex combinations; verify Hermiticity, trace, eigenvalues and purity. 3. Sweep η from 0 to 1 for |+⟩ and plot post-measurement transverse Bloch length √(1−η²) and purity 1−η²/2. 4. Sweep angular separation γ between two pure Bloch vectors; check D=sin(γ/2) for γ∈[0,π], optimal success and entropy. Use eigenvalue routines for Hermitian matrices and threshold tiny negative numerical eigenvalues only within stated tolerance. Existing lab/qubit.py provides a starter; the expanded script linked below adds verification.
## J. Original examination — 40 marks / 60 minutes
? 1 (8). Derive Bloch representation, positivity condition, and purity formula.
! Expand Hermitian trace-one matrix in Pauli basis, coefficients r_i=Trρσ_i. Square r·σ to |r|²I; eigenvalues (1±|r|)/2. Nonnegative iff |r|≤1, sum of squared eigenvalues=(1+|r|²)/2.
? 2 (8). Derive projective measurement probabilities along n and compare with POVM. For r=(0,0,0.5), n=(0,0,1) calculate p±.
! Projectors (I±n·σ)/2 and Pauli trace yield (1±r·n)/2, hence 0.75,0.25. POVM effects merely positive and sum I; state update requires instrument, as D.
? 3 (8). Derive unitary generated by H=ℏΩZ/2 and evolve |+⟩.
! Use Z²=I to get cos(Ωt/2)I−i sin(Ωt/2)Z. Acting gives [e^(−iΩt/2)|0⟩+e^(iΩt/2)|1⟩]/√2, global phase ignored. Bloch r=(cosΩt,sinΩt,0).
? 4 (8). Compute S and purity of diag(0.9,0.1). Compare Shannon entropy after X measurement.
! S=−0.9log₂0.9−0.1log₂0.1≈0.469 bits; purity=0.82. X measurement gives equal probabilities and Shannon entropy 1 bit. Measurement entropy need not equal S.
? 5 (8). Prove optimal equal-prior discrimination and evaluate for overlap magnitude 1/2.
! Optimize Tr(EΔ) by positive eigenspace of Δ as G. F=1/4,D=√3/2, success (1+√3/2)/2≈0.9330.
## K. Revision and references
Distinguish ray from vector, density operator from ensemble, POVM from instrument, and Shannon from von Neumann entropy. Check probability normalization and PSD; do not confuse amplitude overlap with squared fidelity. References: Nielsen & Chuang, Quantum Computation and Quantum Information; Preskill, Quantum Information lecture notes. Curriculum pp. 38–40.
