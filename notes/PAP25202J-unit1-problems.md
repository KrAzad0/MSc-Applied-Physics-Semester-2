# Electrodynamics — Unit I: 35 original problems

## 1. Differential operators

For \(\mathbf A=(2x,-y,3z)\) compute divergence and curl. Is A a gradient field?

**Hint:** Differentiate componentwise.

**Worked solution:** ∇·A=2−1+3=4, curl=0. On all of R³ it is gradient of \(f=x^2-y^2/2+3z^2/2\), plus constant.

## 2. Flux without symmetry

A point charge q lies inside a cube off center. What is total electric flux? Can you divide by six for each face?

**Hint:** Gauss law controls net flux, not distribution.

**Worked solution:** Total q/ε₀. Individual faces generally differ because source position breaks cubic symmetry. Only centered charge gives q/(6ε₀) per face.

## 3. Charge density from field

A radial field inside a sphere is \(E_r=Ar^3\). Determine ρ(r) for r>0.

**Hint:** Use spherical divergence.

**Worked solution:** ∇·E=r⁻² d(Ar⁵)/dr=5Ar², so ρ=5ε₀Ar². Flux tends to zero at origin; no point delta.

## 4. Spherical shell potential

Thin insulating shell radius a has total uniform charge Q. Find φ at r=a/2 and r=2a, zero at infinity.

**Hint:** Integrate radial field.

**Worked solution:** Inside E=0, so φ constant equal to Q/(4πε₀a). Outside φ=Q/(4πε₀r); at 2a it is half the interior value.

## 5. Infinite cylinder

A uniform volume charge ρ fills an infinitely long cylinder of radius a. Derive radial E inside and outside.

**Hint:** Use coaxial Gaussian cylinder.

**Worked solution:** For s<a, E(2πsL)=ρπs²L/ε₀, E=ρs/(2ε₀); for s>a, E=ρa²/(2ε₀s). They match at a.

## 6. Potential from Cartesian field

Given \(\phi=V_0(x^2-y^2)/a^2\), find E and charge density in this region.

**Hint:** Take gradient and Laplacian.

**Worked solution:** E=(−2V₀x/a²,2V₀y/a²,0), ∇²φ=0, so ρ=0. A nonzero field can exist in a source-free region.

## 7. Poisson reconstruction

A one-dimensional potential is \(\phi(x)=V_0\sin(kx)\). Find ρ(x) and E_x.

**Hint:** Use Poisson equation.

**Worked solution:** φ''=−k²V₀ sin(kx), so ρ=ε₀k²V₀ sin(kx); E_x=−kV₀ cos(kx). Derivative of E gives ρ/ε₀.

## 8. Circular loop center

A 20-turn circular coil radius 0.1 m carries 2 A. Compute B at center in vacuum.

**Hint:** Apply Biot–Savart to each turn.

**Worked solution:** B=μ₀NI/(2a)=4π×10⁻⁷×20×2/0.2≈2.51×10⁻⁴ T along the right-hand-rule axis.

## 9. Magnetic force and work

An electron moves along +x in B=B₀ ẑ with no E. Find initial force direction and whether speed changes.

**Hint:** Use electron charge −e.

**Worked solution:** v×B points −y, multiplying by −e gives +y. Force perpendicular to velocity, so dK/dt=0; speed remains constant.

## 10. Steady current check

In a source-free steady region, is \(\mathbf J=(ax,ay,az)\) admissible for a nonzero constant a?

**Hint:** Steady continuity requires divergence zero.

**Worked solution:** ∇·J=3a, nonzero. Hence incompatible with time-independent local charge density unless a=0. If allowed transiently, ∂tρ=−3a.

## 11. Laplace slab

Between planes x=0 and x=L, \(\phi(0)=V_a,\phi(L)=V_b\), with translational symmetry parallel to plates. Solve field.

**Hint:** Integrate φ''=0 twice.

**Worked solution:** φ=V_a+(V_b−V_a)x/L. E_x=−(V_b−V_a)/L constant. Zero volume charge; boundary charges support it.

## 12. Dirichlet uniqueness

Prove that a harmonic potential vanishing on every boundary of a bounded connected region is zero.

**Hint:** Multiply Laplace by φ and integrate.

**Worked solution:** Integrate ∇·(φ∇φ)=abs(∇φ)²+φ∇²φ; boundary and Laplace terms vanish. Integral of nonnegative gradient norm zero; φ constant and zero by boundary.

## 13. Electrostatic energy

A uniformly charged thin spherical shell has radius a and total Q. Find its self-energy by assembly.

**Hint:** Assemble shells with partial charge q.

**Worked solution:** Existing potential q/(4πε₀a); adding dq costs dU=q dq/(4πε₀a). Integrate 0→Q: U=Q²/(8πε₀a), ignoring nonclassical microscopic structure.

## 14. Image charge field

For point charge q at height d above grounded plane, find induced surface density directly below it.

**Hint:** Use image charge −q and differentiate potential.

**Worked solution:** At s=0, real and image fields both point toward plane for q>0. E_z=−2q/(4πε₀d²); σ=ε₀E_z=−q/(2πd²).

## 15. Dipole equator

A dipole p=p ẑ at origin. Find potential and field at point (r,0,0).

**Hint:** Use dipole potential and its gradient, not potential value alone.

**Worked solution:** φ=p cosθ/(4πε₀r²)=0 on equator; E=[3r̂(p·r̂)−p]/(4πε₀r³)=−p ẑ/(4πε₀r³). Zero potential does not mean zero field.

## 16. Finite conductor segment

A straight wire segment from z=0 to L carries current I in +z. Compute B at point (s,0,0) from that segment.

**Hint:** Integrate \(s\,dz/(s^2+z^2)^{3/2}\).

**Worked solution:** B_y=μ₀I L/[4πs√(s²+L²)]. As L→∞, gives half the infinite-wire field. Return circuit contribution not included.

## 17. Arc cancellation

Two concentric semicircular arcs of radii a and 2a carry same current in opposite angular senses, connected by radial segments. Find net B at center.

**Hint:** Radial wires give zero cross product.

**Worked solution:** Inner arc B=μ₀I/(4a) along its right-hand normal, outer opposite μ₀I/(8a); net μ₀I/(8a) in inner-arc direction.

## 18. Loop axis ratio

At what axial distance z is B of a radius a loop half its central value?

**Hint:** Divide axial formula by center field.

**Worked solution:** B(z)/B(0)=(1+z²/a²)^(-3/2)=1/2, so abs(z)=a√(2^(2/3)−1)≈0.766a.

## 19. Nonuniform current wire

Infinite cylinder radius a has \(J_z=J_0s/a\) inside. Derive B(s) inside and outside.

**Hint:** Integrate current through circular cross section.

**Worked solution:** I_enc(s)=2πJ₀ s³/(3a) inside, giving B=μ₀J₀s²/(3a). Total I=2πJ₀a²/3, outside B=μ₀J₀a²/(3s).

## 20. Vector potential choice

For uniform B=B₀ ẑ, compare \(\mathbf A_1=(-B_0y,0,0)\) and \(\mathbf A_2=(0,B_0x,0)\). Find χ with A₂−A₁=∇χ.

**Hint:** Check curl then integrate components.

**Worked solution:** Both curl B₀ ẑ. Difference=(B₀y,B₀x,0)=∇(B₀xy), so χ=B₀xy. Fields unchanged by gauge shift.

## 21. Magnetic divergence

A proposed magnetic field \(\mathbf B=C\mathbf r\) fills an open region. Could it be a classical magnetic field there for C≠0?

**Hint:** Calculate divergence.

**Worked solution:** ∇·B=3C, nonzero, contradicts ∇·B=0 even in a material. No classical magnetic charge in Maxwell theory.

## 22. Faraday circular loop

A circular loop radius a is in spatially uniform B(t)=B₀ cos(ωt) normal to loop. Find signed emf relative to +normal.

**Hint:** Differentiate flux.

**Worked solution:** Φ=πa²B₀ cosωt; emf=πa²B₀ω sinωt. Sign changes with time, zero when B extremal.

## 23. Motional emf direction

A rod along +y of length L moves +x in uniform B=+B ẑ. Which end becomes positive when open circuit? Find voltage.

**Hint:** Lorentz magnetic force on positive charges.

**Worked solution:** u×B=−vB ŷ, positive charges collect at lower-y end; equilibrium E=−u×B=+vB ŷ. Lower-y potential exceeds upper by vBL.

## 24. Crossed fields velocity selector

A particle moves +x, B=B ẑ, E=E ŷ. Find velocity for zero force.

**Hint:** Set E+v×B=0.

**Worked solution:** v×B=−vB ŷ. Zero force for v=E/B. Independent of sign of q, provided q≠0.

## 25. Helical pitch ratio

Two nonrelativistic ions have equal mass and velocity, charges e and 2e in same uniform B. Compare orbit radii and pitches.

**Hint:** Use cyclotron period.

**Worked solution:** Radius and period proportional to 1/abs(q); doubly charged ion has half radius and half pitch for same velocity components. Kinetic energy unchanged.

## 26. Displacement current waveform

Vacuum capacitor area A has \(V(t)=V_0\sin\omega t\), gap d. Neglect fringing. Find displacement current.

**Hint:** E=V/d.

**Worked solution:** I_d=ε₀A ∂tE=ε₀ A V₀ω cosωt/d=C V₀ω cosωt with C=ε₀A/d.

## 27. Charge conservation

Given \(\mathbf J=J_0 x\hat x/L\), initially ρ=ρ₀ uniform. Find ρ(t) locally while J maintained.

**Hint:** Use continuity.

**Worked solution:** ∂tρ=−J₀/L, thus ρ=ρ₀−J₀t/L. Physical maintenance and boundary sources must be consistent; finite region loses charge through its boundary.

## 28. Polarization charge

A slab 0<z<d has \(\mathbf P=P_0 z\hat z/d\), zero outside. Find bulk and both surface bound charges.

**Hint:** Use −∇·P and P·n.

**Worked solution:** Bulk ρ_b=−P₀/d. At z=0, σ_b=0; at z=d, σ_b=P₀. Net bound charge per area −P₀+P₀=0.

## 29. Magnetized cylinder

Long cylinder uniformly magnetized M=M₀ẑ. Find bound volume and side surface currents and ideal interior B with no free current.

**Hint:** Use curl M and M×n.

**Worked solution:** J_b=0. On side n=ŝ, K_b=M₀φ̂; ends K=0. Equivalent infinite solenoid with surface current M₀, B_in=μ₀M₀ ẑ, B_out=0 in infinite limit.

## 30. Surface current jump

Interface z=0 separates two vacuum regions with B₁=0 and B₂=B₀ ŷ. Find sheet current for n=+ẑ.

**Hint:** Use n×(B₂−B₁)/μ₀.

**Worked solution:** K=−B₀ x̂/μ₀. Normal B continuous; tangential B jump supported by this current.

## 31. Two-layer capacitor

Equal thickness d layers ε₁=2ε₀ and ε₂=6ε₀ between plates area A. Find equivalent capacitance and voltage ratio.

**Hint:** D_n constant; V_i=Dd/ε_i.

**Worked solution:** C=A/[d/(2ε₀)+d/(6ε₀)]=3ε₀A/(2d). V₁/V₂=ε₂/ε₁=3, larger voltage on lower permittivity.

## 32. Gauss constraint propagation

Show ∇·E−ρ/ε₀ stays zero if initially zero and continuity holds.

**Hint:** Take divergence of Ampère–Maxwell.

**Worked solution:** 0=μ₀∇·J+μ₀ε₀∂t∇·E. Thus ∂t(∇·E−ρ/ε₀)=−(∇·J+∂tρ)/ε₀=0. Initial satisfaction persists.

## 33. Magnetic vector potential of wire

Infinite wire carrying I along +z has Bφ=μ₀I/(2πs). Choose A=A_z(s) ẑ and find A_z with A_z(s₀)=0.

**Hint:** Cylindrical curl gives Bφ=−dA_z/ds.

**Worked solution:** Integrate \(A_z=-\mu_0 I\ln(s/s_0)/(2\pi)\). ∇·A=0 outside wire. Logarithm means cannot require A→0 at infinity for infinite wire.

## 34. Bound charge continuity

Show \(\rho_b=-\nabla\cdot P,\ \mathbf J_b=\partial_t P+\nabla\times M\) automatically obey local conservation.

**Hint:** Commute smooth derivatives and use divergence of curl.

**Worked solution:** ∂tρ_b+∇·J_b=−∂t∇·P+∇·∂tP+∇·curl M=0; also valid distributionally for interfaces with consistent definitions.

## 35. Synthesis: magnetic field in a capacitor

Ideal circular capacitor of radius a, charging current I(t). Derive B(s,t) inside and outside gap, and verify local Ampère–Maxwell in gap (neglect fringing).

**Hint:** Use I_d(s)=I s²/a² for s<a and cylindrical curl.

**Worked solution:** Bφ=μ₀I s/(2πa²) inside, μ₀I/(2πs) outside. Inside \((\nabla\times B)_z=s^{-1}\partial_s(sB_\varphi)=\mu_0 I/(\pi a^2)=\mu_0\epsilon_0\partial_t E_z\). Outside curl zero in the ideal gap model. Approximation not exact near edges or at high frequency.