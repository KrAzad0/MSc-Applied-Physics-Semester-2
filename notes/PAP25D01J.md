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
