# Quantum Information and Computation — Unit I: 35 original problems

## 1. Normalize a qubit

Normalize \(2|0\rangle+i|1\rangle\) and find Z probabilities.

**Hint:** Norm squared is sum of squared amplitudes.

**Worked solution:** State=(2|0⟩+i|1⟩)/√5; probabilities 4/5,1/5. Relative phase does not affect Z probabilities.

## 2. Global versus relative phase

Compare |+⟩, i|+⟩ and |−⟩. Which represent same state?

**Hint:** Global phase cancels in density operator.

**Worked solution:** First two represent same ray, third orthogonal because inner product (1−1)/2=0. X measurement distinguishes plus and minus.

## 3. Basis expansion

Express |0⟩ and |1⟩ in X eigenbasis.

**Hint:** Invert definitions of plus and minus.

**Worked solution:** |0⟩=(|+⟩+|−⟩)/√2; |1⟩=(|+⟩−|−⟩)/√2. Either gives equal X outcomes.

## 4. Pauli eigenvectors

Find eigenvectors of \(Y=\begin{pmatrix}0&-i\\i&0\end{pmatrix}\).

**Hint:** Solve (Y−λI)v=0 for λ=±1.

**Worked solution:** Eigenstates (|0⟩±i|1⟩)/√2, eigenvalues ±1; orthogonal.

## 5. Bloch coordinates

Find Bloch vector of \(\cos(\pi/6)|0\rangle+e^{i\pi/3}\sin(\pi/6)|1\rangle\).

**Hint:** θ=π/3,φ=π/3.

**Worked solution:** r=(sinθcosφ,sinθsinφ,cosθ)=(√3/4,3/4,1/2). Norm squared 1.

## 6. Overlap

Find squared overlap of |0⟩ and (|0⟩+i|1⟩)/√2.

**Hint:** Inner product, then squared modulus.

**Worked solution:** Amplitude 1/√2, squared overlap 1/2. Bloch vectors z and y have dot zero.

## 7. Density construction

Find density matrix of (|0⟩+i|1⟩)/√2.

**Hint:** Outer product with conjugate.

**Worked solution:** \(\rho=\frac12\begin{pmatrix}1&-i\\i&1\end{pmatrix}\). Trace one, Hermitian, ρ²=ρ.

## 8. Mixture versus superposition

Distinguish equal incoherent mixture of |0⟩,|1⟩ from pure |+⟩ by measurement.

**Hint:** Choose X basis.

**Worked solution:** Mixture I/2 gives both outcomes equally. Pure plus gives + with certainty because of off-diagonal coherence.

## 9. Physical density

Is \(\rho=\begin{pmatrix}0.5&0.7\\0.7&0.5\end{pmatrix}\) valid?

**Hint:** Check positivity.

**Worked solution:** Eigenvalues 1.2,−0.2; negative eigenvalue invalid. Bloch length 1.4>1.

## 10. Basic entropy

Compare Shannon entropy of deterministic and fair binary distributions.

**Hint:** Use \(H=-\sum p\log_2p\).

**Worked solution:** H(1,0)=0; H(1/2,1/2)=1 bit, 0log0=0.

## 11. Pauli algebra

Show XZ=−ZX and compute [X,Z].

**Hint:** Multiply matrices.

**Worked solution:** XZ=[[0,−1],[1,0]]=−iY, ZX=iY; [X,Z]=−2iY.

## 12. Bloch expansion

Derive \(\rho=(I+\mathbf r\cdot\boldsymbol\sigma)/2\) for general qubit.

**Hint:** Pauli matrices plus identity form orthogonal matrix basis.

**Worked solution:** Expand ρ=c₀I+Σc_iσ_i. Trace sets c₀=1/2; multiplying by σ_i and tracing gives c_i=Trρσ_i/2, real.

## 13. Bloch positivity

Derive eigenvalues and allowed region of Bloch vector.

**Hint:** Square r·σ.

**Worked solution:** Antisymmetric cross terms cancel, (r·σ)²=r²I; trace zero gives ±r. Eigenvalues of ρ=(1±r)/2; positive iff r≤1.

## 14. Purity geometry

r=(0.3,0.4,0); find eigenvalues and purity.

**Hint:** Norm r=0.5.

**Worked solution:** Eigenvalues 0.75,0.25; purity=0.75²+0.25²=0.625.

## 15. Tomographic reconstruction

Given ⟨X⟩=0.6,⟨Y⟩=0.2,⟨Z⟩=0.3 reconstruct density.

**Hint:** Insert in Pauli expansion.

**Worked solution:** ρ=[[0.65,0.3−0.1i],[0.3+0.1i,0.35]]. r²=0.49, eigenvalues 0.85,0.15; valid.

## 16. Observable variance

For r=(0,0,0.8), find mean and variance of Z.

**Hint:** Z²=I.

**Worked solution:** Mean 0.8; variance=1−0.64=0.36; standard deviation 0.6.

## 17. Arbitrary measurement axis

Derive probabilities of \(P_\pm=(I\pm\mathbf n\cdot\boldsymbol\sigma)/2\), n unit.

**Hint:** Use Pauli trace orthogonality.

**Worked solution:** TrρP±=¼Tr[I+r·σ±n·σ±(r·σ)(n·σ)]=(1±r·n)/2. Idempotence from (n·σ)²=I.

## 18. Sequential measurements

Start |0⟩, measure X and discard result, then measure Z.

**Hint:** Nonselective measurement dephases in X basis.

**Worked solution:** X outcomes equally likely; state becomes (P_++P_−)/2=I/2. Subsequent Z outcomes equal instead of initial certainty.

## 19. Lüders update

ρ has r=(0.4,0,0.2); perform Z measurement. Find probabilities and states.

**Hint:** Use ρ_a=P_aρP_a/p_a.

**Worked solution:** p₀=0.6,p₁=0.4; selected states |0⟩,|1⟩; unselected density diag(0.6,0.4).

## 20. POVM validity

Do E₁=0.8I,E₂=0.2I form a POVM? What information is gained?

**Hint:** Positive effects summing to identity.

**Worked solution:** Yes; probabilities 0.8,0.2 independent of state, so no information about preparation. Disturbance depends on instrument.

## 21. Unsharp measurement

E±=(I±0.5Z)/2, input |0⟩ or |1⟩. Find plus probability.

**Hint:** Born trace rule.

**Worked solution:** For |0⟩ p+=0.75; |1⟩ p+=0.25. Informative but not perfectly discriminating.

## 22. Measurement instrument

Show M=√E and M'=X√E define same effect.

**Hint:** Compute adjoint products.

**Worked solution:** M†M=E; M'†M'=√E X†X√E=E. Conditional states differ by X conjugation, so POVM not complete instrument.

## 23. Unitary phase

H=ℏΩZ/2, initial |+⟩. State at Ωt=π/2?

**Hint:** Diagonal exponential.

**Worked solution:** State=e^(−iπ/4)(|0⟩+i|1⟩)/√2, hence ray +Y, r=(0,1,0).

## 24. Rotation timing

H=ℏΩX/2, initial |0⟩, Ω>0. Earliest positive time for p₁=3/4?

**Hint:** p₁=sin²(Ωt/2).

**Worked solution:** First Ωt/2=π/3; t=2π/(3Ω). Amplitudes 1/2 and −i√3/2.

## 25. Mixed entropy

Density eigenvalues 0.8,0.2. Find entropy and purity.

**Hint:** Spectral formulas.

**Worked solution:** S=−0.8log₂0.8−0.2log₂0.2≈0.722 bits; purity 0.68.

## 26. Outcome versus state entropy

Pure |0⟩ measured in X basis. Compare before-state entropy, outcome entropy and post-state entropy when outcomes discarded.

**Hint:** Distinguish classical outcomes from quantum states.

**Worked solution:** Before S=0, outcomes H=1 bit; nonselected I/2 gives S=1 bit. Each selected pure output has entropy zero.

## 27. Binary entropy maximum

Derive maximum and concavity of binary entropy.

**Hint:** Differentiate twice.

**Worked solution:** h'=log₂[(1−p)/p], h''=−1/[p(1−p)ln2]<0; maximum at p=1/2, value 1 bit.

## 28. Unsharp disturbance

E±=(I±ηZ)/2, square-root instrument applied to |+⟩. Find nonselected purity.

**Hint:** Compute diagonal Kraus operators and sum outputs.

**Worked solution:** Populations remain 1/2, off-diagonal scales by √(1−η²). Bloch length √(1−η²), purity 1−η²/2. At η=1 complete dephasing.

## 29. Bloch equation

From \(i\hbar\dot\rho=[H,\rho]\), H=ℏΩ·σ/2, derive equation for r.

**Hint:** Use [σ_i,σ_j]=2iε_ijkσ_k.

**Worked solution:** LHS=iℏ dot r·σ/2, RHS=iℏ(Ω×r)·σ/2, hence dot r=Ω×r. Norm conserved since r·(Ω×r)=0.

## 30. Trace distance

Mixed qubits r=(0.6,0,0),s=(0,0,0.8). Find distance and optimal equal-prior success.

**Hint:** Difference eigenvalues ±norm(r−s)/2.

**Worked solution:** Norm difference 1, D=1/2; optimal success=(1+D)/2=0.75.

## 31. Nonorthogonal discrimination

Two pure states have squared overlap 1/4. Find trace distance and optimal equal-prior success.

**Hint:** D=√(1−F).

**Worked solution:** D=√3/2; success=(1+√3/2)/2≈0.9330, below certainty.

## 32. Helstrom proof

Derive optimal equal-prior binary discrimination with effects E,I−E.

**Hint:** Optimize trace over positive eigenspace.

**Worked solution:** P=½[1+Tr(E(ρ−σ))]. In eigenbasis of difference choose E projector onto positive eigenspace. Sum positive eigenvalues equals half trace norm D because trace zero. P_max=(1+D)/2.

## 33. Thermal qubit

Qubit energies 0,Δ at temperature T, canonical state. Derive probability of upper level and entropy.

**Hint:** Use Boltzmann weights and normalization.

**Worked solution:** p₁=e^(−βΔ)/(1+e^(−βΔ))=1/(1+e^(βΔ)), p₀=1−p₁. Entropy in bits h₂(p₁), approaching 0 as T→0⁺ and 1 as T→∞ for Δ>0.

## 34. Information erasure

Estimate ideal Landauer heat bound for resetting unbiased classical bit at 300 K. Compare known bit.

**Hint:** Use k_B T ln2.

**Worked solution:** Bound=1.380649×10⁻²³×300×ln2≈2.87×10⁻²¹ J under standard isothermal reset assumptions. Known fixed bit has no uncertainty to erase; not a universal gate cost.

## 35. Computational synthesis

For ρ(p)=p|0⟩⟨0|+(1−p)|+⟩⟨+|, find p minimizing purity, entropy there, and numerical test.

**Hint:** Bloch r=(1−p,0,p); minimize norm squared.

**Worked solution:** r²=2(p−1/2)²+1/2. Minimum at p=1/2, purity 3/4; eigenvalues (1±1/√2)/2, entropy≈0.601 bits. Sweep p and check eigenvalues, trace, positivity and minimum with Hermitian eigensolver.