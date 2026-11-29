# R235 moving-mask damping budget

Read docs/WORKFLOW.md and the checked export and inputs. At each true zero-floor width t near t_*, use r=e^(−2t), ρ=1−r, α=1+r, κ=1−r², h=2r, E=||w_t||². Let C be the relevant opposite bulk coordinate projection, P=P_s, q=P e_0, x=P A_s, a0=A_−s(0), N=r² I+κ P C P. Avoid confusing the coordinate projection with the minimum ridge cost m=inf_v[r²||v||²+κ||C(v−j)||²] over v in the sector.

The exact stationary equation is N x=r a0 q−ρg P C j. Pair this equation after inversion with P C j and with q. Check the proposed continuous combination
Z_s + [ρ²g²/(4κ²r²a0²)] m_s = [1+E/ρ−a0²]/(4κa0²).
At a zero i whose sign assignment changes, x_i=−g j_i/(1+r), so the rank-one update of N and the constant source leave x unchanged. Verify exact cancellation in the displayed combination through jumps, including multiple simultaneous zeros. At fixed mask, the derivative satisfies D_s=r² Z_s+(κ/4)∂_t Z_s; derive the constant fit derivative and isolate the signed correction after adding them. Establish a finite piecewise description or use a regularity argument that justifies integration.

For the first-tail test itself, either the wider endpoint has |d|≥3/4 and R232 gives root drift of size E/T, or |d|≤3/4, and the uniform Lipschitz bound implies |d|≤7/8 on the preceding width interval of length 1/16. The energy there is comparable to the endpoint energy and the smaller sector carries a fixed share. Apply R234 pointwise over this interval. Check the resulting cap E_*(≲) 1+(T² ∫ D_max dt)^(1/3)+T|L_τ|+Tτ using R233, with t_* fixed as stated. Report explicitly what new prime estimate would be needed for the damping integral and whether the cancellation or derivative helps establish it.

Write only research/gpt-moving-mask-damping-budget-235.md and optional matching artifacts. Do not edit archives or coordination. No further delegation, commits, pushes or ordered Jacobi pairing.
