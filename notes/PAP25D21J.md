PAP25D21J · Elective B · 4 credits · UNIT I · 15 HOURS
# Materials Synthesis: Bulk to Quantum Dots
Fundamentals of Nucleation and Growth Mechanisms · Curriculum pages 41–43 · First-edition study notes

Abstract. A curriculum-aligned Unit I study chapter with definitions, derivations or applied frameworks, worked examples, practice and an original mock assessment. Later units are reserved for future coursework.

## 1. Unit I syllabus & mastery checklist



-  Top-down and bottom-up synthesis
-  Gibbs free energy
-  Classical nucleation theory
-  Material synthesis practical
-  Homogeneous and heterogeneous nucleation
-  Diffusion-controlled growth
-  Reaction- and interface-controlled growth
-  Material synthesis practical
-  Size-dependent thermodynamics
-  Defect origin and impact
-  Surface energy effects
-  Crystalline materials via solid-state reactions

## 2. Lecture notes and derivations


### 1. Synthesis routes and thermodynamic driving force

Top-down methods reduce existing bulk material by milling or lithography; bottom-up methods assemble atoms/ions/molecules by reaction, condensation or crystal growth. Their tradeoffs include defect density, particle size distribution and control of interfaces. At constant T,P the stable equilibrium minimizes G=H−TS. Phase formation requires a negative bulk free-energy change Δg_v (J/m³), but creating interfaces costs positive energy γ (J/m²). Supersaturation in ideal dilute solution provides Δμ=k_BT ln S per growth unit with S>1; Δg_v≈−Δμ/v_m, v_m volume per growth unit. Nucleation can be kinetically suppressed even when thermodynamically favored.




### 2. Classical homogeneous nucleation

Assume spherical nucleus, isotropic constant γ and bulk thermodynamics: $\Delta G(r)=4\pi r^2\gamma+\frac{4\pi}{3}r^3\Delta g_v$. Derivative 8πrγ+4πr²Δg_v=0 yields critical radius $r_*=-2\gamma/\Delta g_v$. Second derivative at r_* is −8πγ, so unstable maximum. Substitute to get $\Delta G_*=16\pi\gamma^3/(3\Delta g_v^2)$. Subcritical clusters tend to shrink and supercritical grow. Rate J≈J₀ exp(−ΔG_*/k_BT), where prefactor includes attachment kinetics. CNT assumes a sharp interface and may fail for atomically small nuclei.




### 3. Heterogeneous nucleation

For spherical cap on flat substrate with contact angle θ, Young relation γ_sv−γ_sl=γ_lv cosθ. Cap volume fraction f=(2+cosθ)(1−cosθ)²/4. Interfacial and bulk free energy reduce to f times spherical expression, so r_* unchanged for same bulk driving force but $\Delta G_*^{het}=f(\theta)\Delta G_*^{hom}$. At θ=180° f=1, θ=0° f=0 in ideal model. Defects, walls and seeds often lower nucleation barriers.




### 4. Growth kinetics

Diffusion to a spherical particle: solve steady radial ∇²c=0 with c(r=R)=c_s and c(∞)=c_∞. Then c(r)=c_∞−(c_∞−c_s)R/r. Inward flux magnitude D(c_∞−c_s)/R. Mass balance gives $dR/dt=D(c_\infty-c_s)/(R c_{solid})$ for dilute solution with c_solid growth-unit concentration, neglecting displaced solute. At constant driving force integrate R²−R₀²=2D(c∞−c_s)t/c_solid. Reaction/interface-controlled growth can be modeled by v=k(c_s−c_eq)/c_solid. In series, matching diffusion and surface flux gives $v=(c_\infty-c_{eq})/[c_{solid}(R/D+1/k)]$. Limit R/D≫1/k is diffusion controlled; opposite limit interface controlled. Surface chemical kinetics and interface attachment can be distinct microscopic mechanisms.




### 5. Size-dependent thermodynamics

Surface contribution scales as R² while bulk volume R³; ratio 3γ/R becomes large at nanoscale. Gibbs–Thomson relation follows from ∂(γ4πR²)/∂N with N=4πR³/(3v_m): curvature chemical potential shift 2γv_m/R. At equilibrium with dilute solution, $c_{eq}(R)=c_{eq}(\infty)\exp[2\gamma v_m/(Rk_BT)]$. Small particles have larger solubility, driving Ostwald ripening (small particles dissolve, large grow). Surface energies also influence morphology; Wulff construction minimizes Σγ_iA_i at fixed volume.




### 6. Defects and crystalline synthesis

Point defects include vacancies, interstitials and substitutions; line defects are dislocations; planar defects include grain boundaries. For dilute equilibrium vacancies with formation free energy G_f, minimizing total free energy including configurational entropy gives n_v/N≈exp(−G_f/k_BT). Defects alter diffusion, optical/electrical properties and nucleation. Solid-state reactions often involve diffusion across contacts and require institutional protocols, characterization and safety review. For practice, compare phase formation, grain growth and defects using published or synthetic data; any real synthesis must be performed under approved supervision, with SOP and waste handling. Use XRD and compare peak positions/widths, do not fabricate experimental observations.




### Formula sheet


$
r_*=-2\gamma/\Delta g_v,\quad \Delta G_*=16\pi\gamma^3/(3\Delta g_v^2),\quad R^2-R_0^2\propto t.
$




## 3. Worked examples and assignment


### Worked 1 — Critical nucleus

γ=0.10 J/m², Δg_v=−10⁸ J/m³. r*=2 nm; barrier=16π(0.1)³/(3×10¹⁶)=1.68×10⁻¹⁸ J≈10.46 eV. At 300 K this is ≈405 k_BT, so homogeneous thermal nucleation is strongly suppressed in this ideal model.




### Worked 2 — Substrate

θ=90°: f=(2+0)(1−0)²/4=1/2. The heterogeneous barrier is half the homogeneous barrier while r* unchanged.




### Worked 3 — Growth law

If R²−R₀²=2Kt with K=10⁻¹⁸ m²/s, R₀=2 nm and t=10 s, R=√(4+20) nm≈4.90 nm. Check that K has units m²/s.




### Assignment

Plot ΔG(r) for three supersaturations; compare f(θ) from 0 to 180 degrees; model diffusion- vs interface-limited radius. Prepare a lab record template rather than inventing measurements.



## 4. Original mock assessment
Practice only — not an official exam pattern. Attempt before revealing solutions.



### Mock test (30 marks · 45 min)

1. Compare top-down and bottom-up synthesis. (5)


2. Derive homogeneous critical radius and barrier. (10)


3. Derive diffusion-controlled growth law for spherical particle. (8)


4. Explain Gibbs–Thomson effect and defects in nanoscale solids. (7)



**Reveal answer key and marking guidance**

1. Break bulk down versus assemble building blocks; discuss scale control and defect tradeoffs.


2. Differentiate surface plus volume free energy, set derivative zero; substitute r* to get barrier.


3. Solve radial Laplace concentration equation, apply boundary values, balance flux with particle growth; integrate dR/dt=K/R.


4. ∂surface energy/∂N=2γv_m/R elevates equilibrium solubility for small particles; defects change transport, growth and spectra.



## 5. Semester roadmap

Unit | Topic | Status | 
Unit 2 | Bulk to Micro: Synthetic methods | Planned — notes not yet written | 
Unit 3 | Synthesis of nanostructured materials | Planned — notes not yet written | 
Unit 4 | Quantum Dots: Physics, Synthesis, and Properties | Planned — notes not yet written | 
Unit 5 | Quantum Dots: Physics, Synthesis, and Properties | Planned — notes not yet written | 

## 6. References & source
Curriculum: SRMIST, M.Sc. Applied Physics with Specialization in Quantum Technology, Regulations 2025, 2026–27, pp. 41–43. Study references (not quotations): Porter, Easterling & Sherif, Phase Transformations in Metals and Alloys; standard classical nucleation theory; course resources pp. 41–43.

Plain-text notes source · All courses
