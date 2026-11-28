# Statistical Mechanics — Unit I: 35 original problems

## 1. Thermal equilibrium

Two systems are separately in thermal equilibrium with a third. Can they have different pressures? Explain.

**Hint:** Separate thermal from mechanical equilibrium.

**Worked solution:** Zeroth law implies equal temperatures, not pressures. Pressures can differ if a rigid partition supports the difference. Thermal equilibrium alone does not imply mechanical or chemical equilibrium.

## 2. State versus path

A gas returns to its initial equilibrium state after absorbing 450 J net heat. Find the net work by the gas and internal-energy change.

**Hint:** Use the first law over a cycle.

**Worked solution:** Since U is a state function, ΔU=0. From ΔU=Q−W, net W=450 J. Neither heat nor work must vanish on a cycle.

## 3. Joule paddle

A 5 kg mass falls 2 m ten times, driving a paddle in an insulated vessel with total heat capacity 1200 J/K. Predict temperature rise (g=9.81 m/s²).

**Hint:** Equate lost gravitational energy to ΔU.

**Worked solution:** Work input=10×5×9.81×2=981 J; Q=0, W_by=−981 J. ΔT=981/1200=0.8175 K, assuming no losses or other energy storage.

## 4. Intensive variables

Combine two identical equilibrium subsystems, neglecting interfaces. What happens to U,S,V,N,T,P, and μ?

**Hint:** Apply extensivity and intensive conjugates.

**Worked solution:** U,S,V,N double. T,P,μ remain unchanged because the density and equilibrium state are unchanged; this requires additive bulk systems.

## 5. Heat and work signs

A gas receives 200 J and is compressed by external work of 80 J. What is ΔU?

**Hint:** Use work by system as positive.

**Worked solution:** Q=200 J, W_by=−80 J, hence ΔU=280 J.

## 6. Isobaric heating

One mole of a monatomic ideal gas is heated at constant pressure by 100 K. Calculate W, ΔU, Q.

**Hint:** Use molar C_V=3R/2 and PV=nRT.

**Worked solution:** W=PΔV=RΔT=831.4 J; ΔU=3RΔT/2=1247.1 J; Q=2078.5 J.

## 7. Isochoric cooling

Two moles of a rigid diatomic ideal gas cool by 40 K (vibrations frozen). Find Q and W.

**Hint:** Volume is fixed.

**Worked solution:** W=0; ΔU=2(5R/2)(−40)=−200R≈−1663 J. Q=ΔU.

## 8. Isothermal compression

One mole of ideal gas at 300 K is reversibly compressed to one-third of its volume. Find Q and W.

**Hint:** Integrate P=nRT/V.

**Worked solution:** W=RT ln(1/3)≈−2740 J, ΔU=0, Q=W≈−2740 J.

## 9. Adiabatic exponent

Starting from first law, derive \(PV^\gamma=\text{constant}\) for a reversible adiabatic ideal gas with fixed heat capacities.

**Hint:** Substitute P=nRT/V and dU=nC_V dT.

**Worked solution:** 0=nC_V dT+nRT dV/V, so dT/T=−(R/C_V)dV/V. Integrate \(TV^{\gamma-1}=C\); multiply by V and use PV=nRT to get \(PV^\gamma=C'\).

## 10. Carnot bound

A proposed engine absorbs 1000 J at 600 K and rejects 300 J at 300 K. Can it operate cyclically?

**Hint:** Compare efficiency with Carnot, or compute reservoir entropy.

**Worked solution:** η=0.7 exceeds 1−300/600=0.5. Reservoir ΔS=−1000/600+300/300=−0.667 J/K; cyclic engine ΔS=0, so impossible.

## 11. Entropy of mixing temperatures

Two identical bodies with constant heat capacity C=100 J/K at 400 and 200 K are brought into insulated contact. Compute final T and total ΔS.

**Hint:** Use energy conservation then reversible entropy integrals.

**Worked solution:** T_f=300 K. ΔS=C ln(300/400)+C ln(300/200)=100 ln(9/8)=11.78 J/K, positive.

## 12. Carnot refrigerator

A reversible refrigerator removes 600 J per cycle from a 270 K compartment, rejecting heat at 300 K. Find work and COP.

**Hint:** Use \(Q_h/T_h=Q_c/T_c\).

**Worked solution:** Q_h=600×300/270=666.7 J; W_in=66.7 J. COP=Q_c/W_in=9.

## 13. Clausius inequality

A cyclic device absorbs 240 J from 480 K and rejects 160 J at 320 K. Determine whether the entropy test is satisfied.

**Hint:** Evaluate signed heat divided by reservoir temperature.

**Worked solution:** ΣQ/T=240/480−160/320=0. Entropy test permits reversible operation; W=80 J. Equality alone does not construct the device.

## 14. Free expansion versus reversible expansion

An ideal gas with one mole doubles its volume in an insulated free expansion. Compare its ΔS with a reversible isothermal path between same endpoints.

**Hint:** Entropy is a state function.

**Worked solution:** Free expansion Q=W=0, ΔU=0, T fixed. For reversible path ΔS=∫PdV/T=R ln2=5.76 J/K. Same ΔS for actual free expansion.

## 15. Entropy as an exact differential

For a simple compressible gas with \(U=C T\) and \(P=aT/V\), show \(\delta Q_{\rm rev}/T\) is exact.

**Hint:** Use dU+PdV.

**Worked solution:** δQ_rev/T=C dT/T+a dV/V=d(C lnT+a lnV). Hence S differs by a constant from that expression.

## 16. Legendre transforms

Derive natural-variable differentials of H,F,G from \(dU=TdS-PdV+\mu dN\).

**Hint:** Apply product rule.

**Worked solution:** H=U+PV gives dH=TdS+VdP+μdN; F=U−TS gives dF=−SdT−PdV+μdN; G=U+PV−TS gives dG=−SdT+VdP+μdN.

## 17. Maxwell relation from F

For \(F(T,V)=-aT\ln(V/V_0)-bT\ln(T/T_0)\) at fixed N, compute S,P and verify the corresponding Maxwell relation.

**Hint:** Differentiate F.

**Worked solution:** S=a ln(V/V₀)+b[ln(T/T₀)+1]; P=aT/V. Both \((\partial S/\partial V)_T\) and \((\partial P/\partial T)_V\) equal a/V.

## 18. Maxwell relation from G

Suppose \(G(T,P)=g(T)+v_0P-\frac12 kP^2+bTP\). Find S,V and check cross derivatives.

**Hint:** Use S=−G_T, V=G_P.

**Worked solution:** S=−g'(T)−bP, V=v₀−kP+bT. S_P=−b=−V_T. k>0 gives negative V_P, consistent with mechanical stability where V>0.

## 19. TdS relation

Starting from entropy S(T,P), derive the TdS equation in T,P variables.

**Hint:** Use a Maxwell relation from G.

**Worked solution:** dS=S_T dT+S_P dP; S_T=C_P/T and S_P=−V_T. Multiply by T: \(TdS=C_PdT-T(\partial V/\partial T)_PdP\).

## 20. General heat capacity

For a liquid with V=10⁻³ m³, T=300 K, α=2×10⁻⁴ K⁻¹ and κ_T=5×10⁻¹⁰ Pa⁻¹, estimate C_P−C_V.

**Hint:** Use \(TV\alpha^2/\kappa_T\).

**Worked solution:** 300×10⁻³×4×10⁻⁸/(5×10⁻¹⁰)=24 J/K for the specified sample.

## 21. Joule coefficient

For \(P=nRT/(V-nb)-an^2/V^2\), derive \((\partial U/\partial V)_T\).

**Hint:** Use \(U_V=TP_T-P\).

**Worked solution:** TP_T=nRT/(V−nb); subtraction gives an²/V². Integrating yields U=f(T)−an²/V.

## 22. Throttling

An ideal gas flows through an insulated porous plug at steady state, with negligible kinetic and potential energy changes. Does its temperature change?

**Hint:** Steady-flow enthalpy conserved.

**Worked solution:** H=U+PV depends only on T for ideal gas. H₁=H₂ implies T₁=T₂ (positive C_P). This is not a reversible adiabatic expansion.

## 23. Joule–Thomson sign

A gas has molar volume 10⁻³ m³/mol, α=0.005 K⁻¹, T=300 K and C_P=30 J/(mol K). Calculate μ_JT.

**Hint:** Use \(V(T\alpha-1)/C_P\).

**Worked solution:** μ_JT=10⁻³(1.5−1)/30=1.67×10⁻⁵ K/Pa≈1.67 K/bar. Pressure drop cools in local linear approximation.

## 24. Third law integral

A crystal has molar heat capacity \(C_V=0.002T^3\) J/(mol K) at low T and unique ground state. Calculate S at 5 K.

**Hint:** Integrate C_V/T.

**Worked solution:** S=0.002×5³/3=0.0833 J/(mol K), assuming model valid throughout.

## 25. Residual entropy

A model solid has two independent ground-state orientations per molecule. Estimate residual molar entropy if degeneracy persists.

**Hint:** Count \(2^N\) ground configurations.

**Worked solution:** S=k_B ln(2^N)=Nk_B ln2. Per mole S=R ln2≈5.76 J/(mol K). A unique perfect-crystal ground state would instead have zero.

## 26. Extensivity test

For a model \(U=aS^2/V+bN^2/V\), test homogeneity and find T,P,μ.

**Hint:** Scale S,V,N together and differentiate.

**Worked solution:** U(λS,λV,λN)=λU. T=2aS/V; P=(aS²+bN²)/V²; μ=2bN/V. TS−PV+μN=U, as Euler theorem predicts.

## 27. Gibbs–Duhem

Derive the Gibbs–Duhem relation from extensivity and explain why T,P,μ cannot all vary independently for a one-component phase.

**Hint:** Differentiate Euler equation and subtract dU.

**Worked solution:** U=TS−PV+μN. dU=T dS−P dV+μdN+S dT−VdP+Ndμ. Compare fundamental differential: SdT−VdP+Ndμ=0, hence dμ=−s dT+v dP.

## 28. Thermodynamic limit

A model has independent local energies of variance σ². Derive the relative energy fluctuation for N copies with nonzero mean e.

**Hint:** Add means and variances.

**Worked solution:** Mean U=Ne, variance=Nσ², standard deviation=√N σ. Relative fluctuation σ/(√N abs(e)); vanishes at fixed nonzero mean as N→∞. Correlations can alter scaling.

## 29. Two-state counting

Six distinguishable independent two-level units have exactly two excitations. Calculate multiplicity and entropy. Compare with three excitations.

**Hint:** Count subsets of excited units.

**Worked solution:** Ω₂=6!/(2!4!)=15; Ω₃=20. Entropies k_B ln15 and k_B ln20; difference k_B ln(4/3), favoring more balanced occupation in this finite system.

## 30. Heat engine with finite reservoirs

Two insulated finite bodies with equal constant heat capacity C, initial temperatures T_h,T_c, drive a reversible engine until equilibrium. Find final T and maximum work.

**Hint:** Conserve total entropy rather than total thermal energy.

**Worked solution:** 0=C ln(T_f/T_h)+C ln(T_f/T_c), so T_f=√(T_hT_c). Work=C(T_h+T_c−2√(T_hT_c)); nonnegative by arithmetic–geometric mean inequality.

## 31. Stability from a potential

At fixed V,N, show positive C_V implies F is concave in T. Explain why minimization is over internal variables, not arbitrary T.

**Hint:** Differentiate F_T=−S.

**Worked solution:** F_TT=−S_T=−C_V/T≤0 for T>0. At externally fixed T,V,N equilibrium minimizes F over admissible internal states; this does not imply convexity in control temperature.

## 32. Nonideal entropy

Derive entropy difference for van der Waals gas with constant total C_V between (T₁,V₁) and (T₂,V₂), fixed N.

**Hint:** Use \(dS=C_VdT/T+P_TdV\).

**Worked solution:** P_T=nR/(V−nb); integration gives ΔS=C_V ln(T₂/T₁)+nR ln[(V₂−nb)/(V₁−nb)]. Attraction a cancels from this derivative; V>nb.

## 33. Reversible heat pump

A house at 295 K loses heat at 1500 W to outside at 275 K. What minimum power can an ideal reversible heat pump consume?

**Hint:** Use heating COP \(T_h/(T_h-T_c)\).

**Worked solution:** COP_h=295/20=14.75; P_min=1500/14.75≈101.7 W. Real pumps require more due to irreversibility.

## 34. Thermodynamic consistency

A proposed equation of state \(P=aT^2/V\) is paired with U depending only on T. Is the pair consistent?

**Hint:** Apply internal-energy derivative identity.

**Worked solution:** U_V=TP_T−P=2aT²/V−aT²/V=aT²/V, nonzero except trivial cases. Therefore U(T) alone is inconsistent; U=aT² ln(V/V₀)+f(T).

## 35. Synthesis: optimize two-level entropy

For N≫1 two-state units with excitation fraction p, derive entropy per unit from binomial counting and show maximum. Then infer sign of temperature if E=Nεp.

**Hint:** Use Stirling and \(\partial S/\partial E=1/T\).

**Worked solution:** s=−k_B[p ln p+(1−p)ln(1−p)]. s'=k_B ln[(1−p)/p], s''=−k_B/[p(1−p)]<0. Maximum p=1/2. \(1/T=(k_B/\epsilon)\ln[(1-p)/p]\): negative for p>1/2 in this bounded-spectrum model; not ordinary unbounded ideal gas.