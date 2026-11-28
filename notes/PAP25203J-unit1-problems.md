# Solid State Physics — Unit I: 35 original problems

## 1. Lattice and basis

Square array with A at corners and B at centers, A and B distinct. Identify Bravais lattice and basis.

**Hint:** Translations preserve species.

**Worked solution:** Square lattice a x̂,a ŷ; basis A=(0,0), B=(a/2,a/2). Center translation swaps species, so is not a Bravais translation.

## 2. Primitive area

Find area for primitive vectors (3,0),(1,2) Å.

**Hint:** Use determinant.

**Worked solution:** abs(det)=6 Å²; every primitive cell has this area.

## 3. Integer translation

With a₁=(2,0),a₂=(1,1), are (3,1),(2,1) lattice points?

**Hint:** Solve integer coefficients.

**Worked solution:** First has n₁=n₂=1; second requires n₁=1/2, so not a lattice point.

## 4. Wigner–Seitz

Construct Wigner–Seitz cell of rectangular lattice with periods a,b.

**Hint:** Bisect lines to nearest axial neighbors.

**Worked solution:** −a/2≤x≤a/2 and −b/2≤y≤b/2. Farther bisectors do not cut rectangle; area ab.

## 5. Centered rectangle

When does a centered rectangular cell become a rotated square lattice?

**Hint:** Inspect primitive metric.

**Worked solution:** Primitive vectors (a/2,b/2),(−a/2,b/2) have equal length and dot (b²−a²)/4; orthogonal if a=b.

## 6. Cell counting

How many points in a conventional cell with corners and six face centers?

**Hint:** Account for sharing.

**Worked solution:** 8/8+6/2=4; conventional FCC.

## 7. Miller indices

Find indices for intercepts −2a,3b,∞.

**Hint:** Reciprocate fractional intercepts.

**Worked solution:** (−1/2,1/3,0)×6=(−3,2,0).

## 8. Direction indices

Find indices of displacement 2a−b+3c, where a,b,c are basis vectors.

**Hint:** Direct coefficients, not intercepts.

**Worked solution:** [2 −1 3]; plane indices instead use reciprocal intercepts.

## 9. Cubic spacing

For a=4 Å, find d_100,d_110,d_111.

**Hint:** \(d=a/\sqrt{h^2+k^2+l^2}\).

**Worked solution:** 4, 2.828, 2.309 Å respectively.

## 10. Bragg angle

Instrument reports 2θ=60°, λ=1.5 Å. Find first-order d.

**Hint:** Halve measured angle.

**Worked solution:** θ=30°, d=λ/(2sinθ)=1.5 Å.

## 11. Plane angle

Find angle between cubic (110) and (111).

**Hint:** Dot product of normals.

**Worked solution:** cosθ=2/√6, θ=35.26°.

## 12. Noncubic normal

Orthorhombic a=2,b=4,c=6 Å. Compare normal to (110) with direction [110].

**Hint:** Reciprocal versus direct basis.

**Worked solution:** Normal ∥(1/2,1/4,0)∥(2,1,0); direct [110]∥(2,4,0). Not parallel.

## 13. BCC primitive volume

Vectors a/2 times (−1,1,1),(1,−1,1),(1,1,−1). Find volume.

**Hint:** Scalar triple product.

**Worked solution:** Integer determinant=4, volume=(a/2)³×4=a³/2.

## 14. BCC packing

Derive hard-sphere radius and packing fraction.

**Hint:** Touch along body diagonal.

**Worked solution:** 4r=√3a; APF=2(4πr³/3)/a³=π√3/8≈0.680.

## 15. FCC coordination

Find nearest-neighbor distance and count.

**Hint:** Enumerate permutations of (±a/2,±a/2,0).

**Worked solution:** Distance a/√2; 3 zero-coordinate choices×4 signs=12.

## 16. HCP ratio

Derive ideal c/a from close-packed layers.

**Hint:** Use tetrahedral geometry.

**Worked solution:** Horizontal offset a/√3, interlayer height √(a²−a²/3)=a√(2/3), c=2h, ratio √(8/3).

## 17. Density inversion

Monatomic FCC a=3.60 Å, density 8.90 g/cm³. Find molar mass.

**Hint:** Four atoms per conventional cell.

**Worked solution:** M=ρa³N_A/4≈62.5 g/mol. Not a unique elemental identification.

## 18. Reciprocal 2D basis

Direct vectors (2,0),(1,3) Å. Derive reciprocal vectors.

**Hint:** Solve a_i·b_j=2πδ_ij.

**Worked solution:** b₁=(π,−π/3), b₂=(0,2π/3) Å⁻¹; verify four dot products.

## 19. Reciprocal volume

Prove reciprocal primitive volume is (2π)³/v.

**Hint:** Write reciprocal matrix B=2π A^(-T).

**Worked solution:** Absolute determinant gives (2π)³/abs(det A)=(2π)³/v.

## 20. First zone

For period a, fold k=3π/(2a) into first Brillouin zone.

**Hint:** Subtract reciprocal vector.

**Worked solution:** Zone [−π/a,π/a]; subtract 2π/a to obtain −π/(2a).

## 21. BCC dual

Use primitive vectors in problem 13 to identify reciprocal lattice.

**Hint:** Solve dual equations.

**Worked solution:** b₁=(2π/a)(0,1,1), cyclic permutations give FCC primitive basis with conventional parameter 4π/a.

## 22. Laue phase

Derive constructive interference condition for translation a.

**Hint:** Relative phase e^(iq·a).

**Worked solution:** Requires q·a=2πm. All primitive translations give q=G.

## 23. Bragg accessibility

Can λ=1.5 Å diffract in first order from d=0.6 Å?

**Hint:** Check allowed sine.

**Worked solution:** sinθ=1.5/1.2=1.25, impossible; higher orders also impossible.

## 24. Ewald radius

For λ=2 Å, is G magnitude 7 Å⁻¹ accessible in elastic scattering?

**Hint:** Maximum momentum transfer 2k.

**Worked solution:** k=π Å⁻¹; maximum 2π≈6.283 Å⁻¹, so inaccessible.

## 25. BCC structure factor

Find F_100,F_110,F_211 for identical atoms f.

**Hint:** Sum corner and body-center phases.

**Worked solution:** F=f[1+(−1)^(h+k+l)]; values 0,2f,2f.

## 26. Binary ordering

A at origin, B at (1/2,1/2,1/2). Can odd-sum peaks appear?

**Hint:** Factors differ by species.

**Worked solution:** F=f_A+(−1)^(h+k+l)f_B. Odd gives f_A−f_B, nonzero if unequal. Underlying lattice simple cubic.

## 27. FCC extinctions

Derive selection rule; classify (112),(311),(400).

**Hint:** Sum four conventional sites.

**Worked solution:** F=f[1+(−1)^(h+k)+(−1)^(h+l)+(−1)^(k+l)]. Only uniform parity survives; first forbidden, last two allowed.

## 28. Diamond extinctions

FCC with extra identical basis at (1/4,1/4,1/4). Test (200),(220),(222),(400).

**Hint:** Multiply FCC factor by \(1+e^{i\pi(h+k+l)/2}\).

**Worked solution:** Sums 2,4,6,4 give extra factors 0,2,0,2. Only (220),(400) allowed.

## 29. Point form factor

Electron density \(n=N_e\delta^3(\mathbf r)\). Find f(q) and contrast extended density.

**Hint:** Fourier transform.

**Worked solution:** f=N_e for every q. Extended integrable density has f(0)=N_e and decays to zero as q→∞.

## 30. Gaussian form factor

Normalize \(n(r)=Ce^{-r^2/a^2}\) to N_e; derive Fourier transform.

**Hint:** Separate 3 Gaussian integrals.

**Worked solution:** C=N_e/(π^(3/2)a³); f(q)=N_e exp(−a²q²/4). Intensity envelope exp(−a²q²/2).

## 31. Uncertainty

λ=1.540 Å negligible uncertainty, 2θ=40.0°±0.2° standard uncertainty. Find d±σ_d.

**Hint:** Use radians for σθ.

**Worked solution:** θ=20°, σθ=0.001745 rad. d=2.251 Å, σ_d=d cotθ σθ≈0.0108 Å.

## 32. Powder ambiguity

Peak sin²θ ratios 1:2:3:4. Is BCC uniquely established?

**Hint:** Compare allowed index norms.

**Worked solution:** BCC first norms 2,4,6,8 fit (110),(200),(211),(220); SC norms 1,2,3,4 also fit. Need more peaks or independent lattice scale/intensity.

## 33. Lattice parameter

FCC d_111=2.080 Å,d_200=1.805 Å. Calculate a estimates and mean.

**Hint:** Multiply d by index norm.

**Worked solution:** a₁=3.603 Å,a₂=3.610 Å, mean≈3.606 Å. Compare difference with uncertainties.

## 34. Finite crystal peaks

Derive intensity of N equally spaced identical scatterers and first-zero width.

**Hint:** Geometric sum of phase factors.

**Worked solution:** Intensity \(I\propto\sin^2(Nqa/2)/\sin^2(qa/2)\), limiting N² at principal maxima. First zeros Δq=±2π/(Na); width shrinks with N.

## 35. Hexagonal metric

Direct vectors (a,0),(a/2,√3a/2); find dual vectors and d_10,d_11.

**Hint:** Use dual equations and d=2π/G magnitude.

**Worked solution:** b₁=(2π/a,−2π/(√3a)), b₂=(0,4π/(√3a)). G_10 and G_11 both magnitude 4π/(√3a); both spacings √3a/2.