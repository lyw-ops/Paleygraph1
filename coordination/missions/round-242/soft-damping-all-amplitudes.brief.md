# R242 positive-floor soft observation at all amplitudes

Read docs/WORKFLOW.md, checked mission and sources. Use actual t near t_* with r=e^(−2t), ρ=1−r, κ=1−r², true positive floor τ/n, A_s=(u+s w)/2 and x_s=P_s A_s. Follow the hard observation in research/gpt-adaptive-paired-damping-234.md and research/gpt-moving-mask-damping-budget-235.md as prior formulas for comparison. No energetic top premise.

On the bulk let C_s=diag(A_−s/u) and set it zero at root. These two soft diagonals sum to the bulk identity. With l_i=τ/(n u_i) bulk and zero at root, C_s A_s=l and C_−s A_−s=l. Let N_s=r²I+κP_s C_s P_s on sector s, q_s=P_s e0, a0=A_−s(0). Check the exact equation N_s x_s=r a0 q_s−ρg P_s C_s j+(1+r)P_s l. The harmonic term satisfies ||C_s^(-1/2)l||²≤τ on the bulk. Thus ||N_s^(-1/2)P_s l||≲√τ and ||N_s^(-1)P_s l||≲√τ/r. Keep these separate: for root size r√Z_s at critical Z_s~√T, τ=o(T^(-3/2)) would make the first relative error small, while beating a T^(-1/4) counting-norm tolerance via the second alone requires τ=o(T^(-5/2)).

For M_s=4 N_s the same complementary off-root orthogonality used in R234 should survive with weighted norms C_s^(1/2). Check if both true sector energies can be related to the soft rooted heights and constant fit, or isolate the soft residual obstructing the hard paired scalar energy split. Look for a substantive exact identity or proved scale implication in the critical-or-larger range, including lower-only rows. Treat consistency across a zero-floor limit or a whole-width interval as unproved unless you have an actual quantitative estimate. First credited tail only.

Write only research/gpt-soft-damping-all-amplitudes-242.md and optional matching evidence. No edits to earlier artifacts or coordination, further delegation, commits or pushes.
