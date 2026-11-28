# Atomic and Molecular Physics — Unit I: 35 original problems

## 1. Quantum number filter

Which triples (n,l,m) are allowed: (3,2,−2), (2,2,0), (3,1,2), (1,0,0)?

**Hint:** Apply l<n and abs(m)≤l.

**Worked solution:** First and fourth allowed; second l≥n, third abs(m)>l.

## 2. Shell degeneracy

Find spatial and spin-inclusive degeneracy for n=4 hydrogen.

**Hint:** Sum 2l+1 for l=0,1,2,3.

**Worked solution:** 1+3+5+7=16 spatial states, doubled to 32 including spin before splittings.

## 3. Hydrogenic scaling

Compare ground binding energy and radial scale of H and Li²⁺, neglect recoil.

**Hint:** Energy ∝Z²; radius ∝1/Z.

**Worked solution:** Li²⁺ Z=3, binding 122.4 eV, radius a₀/3 versus hydrogen 13.6 eV and a₀.

## 4. Normalize exponential

Normalize \(\psi=Ae^{-r/b}\) in 3D.

**Hint:** Integrate spherical volume.

**Worked solution:** 1=4πabs(A)²×2!/(2/b)³=πb³abs(A)²; choose A=1/√(πb³).

## 5. Radial maximum

For 1s exponential with scale b, compare peak probability density and peak radial probability.

**Hint:** Radial probability includes r².

**Worked solution:** Density peaks at zero; radial distribution r²e^(−2r/b) derivative vanishes at r=b, its maximum.

## 6. Orbital moment

For l=2,m_l=−1 electron find μ_L,z and magnitude.

**Hint:** Electron charge negative.

**Worked solution:** μ_z=−μ_Bm_l=+μ_B; magnitude μ_B√6.

## 7. Spin Zeeman

Electron spin up along positive B. Find moment and energy.

**Hint:** H=−μ·B; g_s≈2.

**Worked solution:** μ_z≈−μ_B, energy +μ_B B. Down state lower by 2μ_B B.

## 8. E1 transitions

Compare H 3d→2p, 2s→1s, 2p→1s electric dipole transitions.

**Hint:** Δl=±1 and parity change.

**Worked solution:** First and third allowed subject to magnetic rules. 2s→1s E1 forbidden but can decay via two photons.

## 9. Balmer wavelength

Find H n=4→2 wavelength ignoring recoil, R∞=1.09737×10⁷ m⁻¹.

**Hint:** Use Rydberg formula.

**Worked solution:** 1/λ=R∞(1/4−1/16)=3R∞/16; λ≈486.0 nm.

## 10. Exchange symmetry

Two electrons occupy identical spatial orbital. Which spin symmetry allowed?

**Hint:** Total fermion state antisymmetric.

**Worked solution:** Spatial part symmetric, so spin singlet (αβ−βα)/√2. Triplet gives zero antisymmetrized state.

## 11. Reduced mass

Find finite proton mass correction to H binding relative to infinite nucleus, m_p=1836m_e.

**Hint:** Reduced mass enters Coulomb energy.

**Worked solution:** μ/m_e=1836/1837=0.999456. Binding reduced by ~0.0544%.

## 12. Radial Schrödinger

Show substitution u=rR removes first radial derivative.

**Hint:** Use radial Laplacian.

**Worked solution:** r⁻²(r²R')'=u''/r. Multiply radial equation by r to obtain \(-\hbar^2u''/(2\mu)+[\hbar^2l(l+1)/(2\mu r^2)+V]u=Eu\).

## 13. Series termination

Given \(xv''+(2l+2-x)v'+(\lambda-l-1)v=0\), derive coefficient recurrence and termination condition.

**Hint:** Insert v=Σa_j x^j.

**Worked solution:** Coefficient gives (j+1)(j+2l+2)a_(j+1)=(j+l+1−λ)a_j. Normalizable regular Coulomb state requires termination λ=n_r+l+1=n, giving hydrogenic E∝−Z²/n².

## 14. Radius moments

For 1s with b=a₀/Z, find mean and variance of r.

**Hint:** Radial probability 4r²e^(−2r/b)/b³.

**Worked solution:** Integrate factorial moments: mean 3b/2, second moment 3b²; variance 3b²/4, standard deviation √3b/2.

## 15. Landé factor proof

Derive g_J for LS coupling, g_s=2.

**Hint:** Project L,S onto J using angular momentum squares.

**Worked solution:** \(g_J=[\langle L\cdot J\rangle+2\langle S\cdot J\rangle]/[\hbar^2J(J+1)]=1+[J(J+1)+S(S+1)-L(L+1)]/[2J(J+1)]\). J=0 excluded; diagonal first-order moment vanishes.

## 16. Zeeman pattern

Find weak-field g and shifts of \({}^{2}D_{5/2}\) in units μ_B B.

**Hint:** L=2,S=1/2,J=5/2.

**Worked solution:** g=1+[35/4+3/4−6]/(35/2)=6/5. Shifts −3,−1.8,−0.6,0.6,1.8,3.

## 17. Spin–orbit levels

For l=3,s=1/2 find j values and eigenvalues of L·S/ℏ².

**Hint:** Use J²−L²−S².

**Worked solution:** j=7/2 and 5/2; shifts 3/2 and −2. For H_SO=ζL·S/ℏ² gap=7ζ/2.

## 18. Weighted center

Show weighted mean spin–orbit shift of one l≥1 electron vanishes.

**Hint:** Degeneracies 2j+1.

**Worked solution:** Upper contribution (2l+2)ζl/2; lower contribution −2lζ(l+1)/2; sum zero.

## 19. LS coupling

Two nonequivalent electrons p and d. List L,S,J possibilities and count states.

**Hint:** Add orbital and spin momenta.

**Worked solution:** L=1,2,3; S=0,1. Singlets J=L; triplets J=L−1,L,L+1. Total 3×5×4=60 magnetic states.

## 20. jj coupling

Two nonequivalent electrons j₁=1/2,j₂=5/2. Find J and verify total dimension.

**Hint:** Triangle rule.

**Worked solution:** J=2,3; dimensions 5+7=12=(2j₁+1)(2j₂+1).

## 21. Equivalent p²

Derive allowed LS terms for two equivalent p electrons.

**Hint:** Orbital exchange phase (−1)^(2l−L).

**Worked solution:** L=0,2 symmetric requires singlet; L=1 antisymmetric requires triplet. Terms ¹S₀,¹D₂,³P₀,₁,₂; total 1+5+9=15=C(6,2).

## 22. Relativistic kinetic

Expand relativistic energy to p⁴ and express expectation of p⁴ for Coulomb state.

**Hint:** Binomial expansion and Hermiticity.

**Worked solution:** K=p²/(2m)−p⁴/(8m³c²)+...; p²ψ=2m(E−V)ψ gives \(\langle p^4\rangle=4m^2\langle(E-V)^2\rangle\) by norm squared.

## 23. Fine structure gap

Using \(E_{nj}^{(4)}=-mc^2\alpha^4[1/(j+1/2)-3/(4n)]/(2n^3)\), compute 2p₃/₂ minus 2p₁/₂.

**Hint:** Common n terms cancel.

**Worked solution:** Gap=mc²α⁴/(4n³)=mc²α⁴/32≈4.53×10⁻⁵ eV in leading infinite-mass approximation.

## 24. Darwin term

Why does Coulomb Darwin contact term vanish for l>0?

**Hint:** Laplacian of 1/r is −4πδ³(r).

**Worked solution:** ∇²V=Ze²δ³(r)/ε₀. Expectation ∝abs(ψ(0))²; radial behavior r^l vanishes at origin for l>0.

## 25. Hyperfine levels

I=1,J=1/2, coupling \(A I\cdot J/\hbar^2\). Find F energies and degeneracy.

**Hint:** Use F²−I²−J².

**Worked solution:** F=1/2 gives E=−A, degeneracy 2; F=3/2 gives E=A/2, degeneracy 4. Gap 3A/2.

## 26. Determinant normalization

Normalize antisymmetric state \(C[a(1)b(2)-b(1)a(2)]\) for orthonormal spin orbitals.

**Hint:** Cross overlaps zero.

**Worked solution:** Norm=2abs(C)²; C=1/√2. Exchange changes sign; identical orbitals give zero.

## 27. Direct and exchange

Derive Coulomb expectation of two-electron determinant.

**Hint:** Expand four terms.

**Worked solution:** Two direct terms J_ab, two negative exchange terms −K_ab; normalization half gives J_ab−K_ab. Unlike-spin exchange zero.

## 28. HF orbital sum

Show why sum of canonical HF orbital energies is not total energy.

**Hint:** Compare orbital Fock expectations and determinant expectation.

**Worked solution:** Σ ε_i=Σ h_ii+Σ_ij(J_ij−K_ij); E_HF=Σ h_ii+½Σ_ij(J_ij−K_ij). Subtract half pair sum.

## 29. Constrained HF

Why does variational HF use matrix multipliers?

**Hint:** All orthonormality constraints matter.

**Worked solution:** Vary E−Σ_ijΛ_ij(⟨χ_i,χ_j⟩−δ_ij) with respect to conjugate orbitals; Fχ_i is linear combination of occupied χ_j. Hermitian multiplier diagonalization gives canonical Fχ_i=ε_iχ_i.

## 30. Helium screening trial

Minimize \(E(\zeta)=\zeta^2-4\zeta+5\zeta/8\) in Hartree.

**Hint:** Set derivative zero.

**Worked solution:** 2ζ−4+5/8=0 ⇒ ζ=27/16; second derivative 2>0; E=−729/256=−2.84765625 Ha. Restricted trial, not full HF.

## 31. Helium Coulomb integral

Normalized density \(n=\zeta^3 e^{-2\zeta r}/\pi\). Derive direct Coulomb integral.

**Hint:** Average angular kernel 1/max(r,s), split regions.

**Worked solution:** J=32ζ⁶∫₀∞ds s²e^(−2ζs)∫_s∞dr r e^(−2ζr). Inner=e^(−2ζs)[s/(2ζ)+1/(4ζ²)]. Factorial moments with 4ζ yield J=5ζ/8.

## 32. Singlet/triplet separation

Frozen He 1s2s orbitals with J=0.30 Ha,K=0.04 Ha. Compare interaction energies.

**Hint:** Spatial symmetry opposite spin.

**Worked solution:** Singlet spatial symmetric J+K=0.34 Ha; triplet antisymmetric J−K=0.26 Ha; gap 0.08 Ha.

## 33. Alkali defects

Model δ_s=1.3,δ_p=0.8, n=3,R_M=13.6 eV. Find levels and emission wavelength.

**Hint:** Use quantum-defect formula.

**Worked solution:** E_s=−13.6/1.7²≈−4.706 eV,E_p≈−2.810 eV. Gap≈1.896 eV, λ≈654 nm. Model, not measured element spectrum.

## 34. HF matrix problem

Transform FC=SCε, S positive definite, to ordinary Hermitian eigenproblem.

**Hint:** Use symmetric orthogonalization.

**Worked solution:** Set C=S^(−1/2)C'; multiply left by S^(−1/2), yielding S^(−1/2)FS^(−1/2)C'=C'ε. Rebuild F from density and iterate.

## 35. Spectral scales

Compare H hyperfine gap h×1.42 GHz with electron Zeeman gap 2μ_B B. Estimate matching field.

**Hint:** Use h=4.136×10⁻¹⁵ eV s, μ_B=5.788×10⁻⁵ eV/T.

**Worked solution:** Gap≈5.87×10⁻⁶ eV; B≈0.0507 T. Comparable scales, not an exact level crossing; full coupled Hamiltonian required.