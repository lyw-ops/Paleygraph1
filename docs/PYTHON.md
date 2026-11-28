# Python tools

This catalogue covers **823 Python files** from published snapshot [62a48c6](https://github.com/lyw-ops/Paleygraph1/tree/62a48c62f45961e407e1272cdd4446bafb3db766). It is built from Git objects, so uncommitted files are excluded.

## One entry point

Listing and inspecting tools use only the Python standard library. Use the project interpreter to run mathematical programs after installing [requirements.txt](../requirements.txt).

```sh
python3 scripts/paley.py list
python3 scripts/paley.py list --group response
python3 scripts/paley.py list --round 91
python3 scripts/paley.py show theta
.venv/bin/python -B scripts/paley.py run theta --certify 5 13 41
.venv/bin/python -B scripts/paley.py run research/real-two-marks-91-check.py
```

`list` shows the shared tools and maintenance utilities by default; `--all` includes the round archive. Tool selectors accept a catalogue path, or a unique filename or stem. `show` reads catalogue metadata without importing the selected program.

`run` uses the interpreter that invoked this entry point, executes the existing file from the repository root and adds `python/` and the root to `PYTHONPATH`. Arguments, stdout, stderr and exit status belong to the selected program. Relative input/output paths are resolved from the repository root. A run uses this checkout, including any local modifications; the catalogue is not a frozen execution environment.

Shared sources live in [`python/`](../python/). See the [replay guide](REPLAY.md) for commands from the original root layout. Some round scripts have fixed parameters and run immediately; use `show` to inspect their description before execution.

## Shared tools by function

### Theta and witnesses

The ordinary theta programs and explicit witness families.

| Source | Purpose |
| --- | --- |
| [theta.py](../python/theta.py) | Compute and certify ordinary theta for both Paley localization supports. |
| [witnesses.py](../python/witnesses.py) | Compare low-dimensional, edge-supported theta witness families. |

### Smoothing and signed iterates

Fourier smoothing, mixed feedback and signed drift.

| Source | Purpose |
| --- | --- |
| [feedback.py](../python/feedback.py) | Measure mixed correlations and fourth-update terms in Fourier smoothing. |
| [log_means.py](../python/log_means.py) | Probe the mean bulk logarithm along the Paley smoothing path. |
| [signed_drift.py](../python/signed_drift.py) | Compare signed iterate correlations with stationary and LP spectra. |
| [smoothing.py](../python/smoothing.py) | Probe the marked coordinate in complementary Fourier smoothing. |
| [square_control.py](../python/square_control.py) | Compare smoothing over prime and prime-square field orders. |

### Stationary response

Marked response, resolvents, stationary modes and sitewise changes.

| Source | Purpose |
| --- | --- |
| [coset_activation_probe.py](../python/coset_activation_probe.py) | Compare marked inverses after splitting the stationary diagonal by cosets. |
| [exterior_focus.py](../python/exterior_focus.py) | Compare an exterior chosen by Jacobi products with a stationary reference. |
| [response_shift.py](../python/response_shift.py) | Replay the marked response for a prescribed, nearly saturated frequency set. |
| [response_windows.py](../python/response_windows.py) | Compare signed resolvent windows and the mixed stationary tail at the mark. |
| [sensitivity.py](../python/sensitivity.py) | Measure the theta certificate's response to the marked smoothing weight. |
| [stationary_attenuation.py](../python/stationary_attenuation.py) | Check the weighted transfer identities for sitewise diagonal changes. |
| [stationary_defect_tail.py](../python/stationary_defect_tail.py) | Separate the low dissipation modes in the averaged half-angle tail. |
| [stationary_mark_constant.py](../python/stationary_mark_constant.py) | Compare marked and constant responses in each stationary sign block. |
| [stationary_modes.py](../python/stationary_modes.py) | Probe the coupling of a near-zero direction to the stationary Paley iterate. |
| [stationary_ordered.py](../python/stationary_ordered.py) | Replay the one-sided weighted bulk identities at a stationary pair. |
| [stationary_secant.py](../python/stationary_secant.py) | Compare a half-angle inverse and weighted trial residuals at Paley orders. |
| [subgroup_modes.py](../python/subgroup_modes.py) | Compare Paley subgroup compressions with the stationary marked response. |

### Witness repair

Point, coset and negative-part repairs of proposed witnesses.

| Source | Purpose |
| --- | --- |
| [bulk_caps.py](../python/bulk_caps.py) | Compare capped stationary Fourier mass with fixed-depth smoothing. |
| [coset_majorants.py](../python/coset_majorants.py) | Compare Fourier repairs that combine point and subgroup-coset witnesses. |
| [endpoint_mixture.py](../python/endpoint_mixture.py) | Combine projected reference trials and selected Fourier tests at the theta endpoint. |
| [iterate_majorants.py](../python/iterate_majorants.py) | Build Fourier certificates from averaged iterates and translated witnesses. |
| [negative_pairing.py](../python/negative_pairing.py) | Compare the projected-iterate negative pairing with stationary-free bounds. |

### Quadratic regularization

Regularized programs, energy bounds and one-sided penalties.

| Source | Purpose |
| --- | --- |
| [one_sided_penalty.py](../python/one_sided_penalty.py) | Measure and enclose marks at fixed inverse penalties along the one-sided path. |
| [quadratic_angle.py](../python/quadratic_angle.py) | Certify normalized sector energies using a single larger-width trial. |
| [quadratic_compression.py](../python/quadratic_compression.py) | Measure the two marked compression costs on the actual quadratic support. |
| [quadratic_fourth.py](../python/quadratic_fourth.py) | Enclose the reciprocal theta path's fourth moments and signed derivative. |
| [quadratic_gap.py](../python/quadratic_gap.py) | Bound one sign's energy at a width from a nonnegative larger-width trial. |
| [quadratic_theta.py](../python/quadratic_theta.py) | Evaluate reciprocal regularized Paley theta programs by FFT. |
| [rational_endpoint.py](../python/rational_endpoint.py) | Test rational rooted Paley spectra using exact primitive-layer resultants. |

### Endpoint geometry

Endpoint supports, tangents, extensions and exact finite checks.

| Source | Purpose |
| --- | --- |
| [endpoint_extension_certificate.py](../python/endpoint_extension_certificate.py) | Check an endpoint extension with a genuinely active nonnegativity constraint at p=97. |
| [endpoint_norm.py](../python/endpoint_norm.py) | Probe least-norm theta endpoints and marked support compressions. |
| [endpoint_tangent.py](../python/endpoint_tangent.py) | Compare the first one-sided penalty switch and its mark sensitivity. |
| [endpoint_tangent_certificate.py](../python/endpoint_tangent_certificate.py) | Certify the first one-sided switch on the larger theta side at p=809. |
| [parallel_kernel_11.py](../python/parallel_kernel_11.py) | Replay marked endpoint norm bounds using the paired-support linear programs. |
| [parallel_sampling_12.py](../python/parallel_sampling_12.py) | Replay folded support counts and centered leakage on Paley interval samples. |
| [square_endpoint_rank.py](../python/square_endpoint_rank.py) | Certify the finite cases in square-endpoint uniqueness by exact modular rank. |

### Cosets, ranks and sparse geometry

Subgroups, phase profiles, ranks and sparse frequency models.

| Source | Purpose |
| --- | --- |
| [coset_bands.py](../python/coset_bands.py) | Compare signed spectral gaps on unions of frequency cosets. |
| [coset_defects.py](../python/coset_defects.py) | Enumerate sign defects on self-inverse cosets at near-square prime orders. |
| [coset_phase_certificate.py](../python/coset_phase_certificate.py) | Exhaust the necessary Fourier profiles for a critical coset cover. |
| [coset_phase_check.py](../python/coset_phase_check.py) | Check difference cliques for cyclic sums of equally weighted characters. |
| [critical_sets.py](../python/critical_sets.py) | Search for critical-size frequency sets with small mean Jacobi deficit. |
| [face_ranks.py](../python/face_ranks.py) | Check the two-label rank integral for small Paley localizations. |
| [mobius_probe.py](../python/mobius_probe.py) | Count overlaps of subgroups under the Möbius map on square roots. |
| [neighbor_compression.py](../python/neighbor_compression.py) | Measure the largest signed additive Paley eigenvalue on common neighbors. |
| [parallel_sparse_check.py](../python/parallel_sparse_check.py) | Recheck the collision comparison and deterministic sparse square control. |
| [poisson_weights.py](../python/poisson_weights.py) | Probe random sparse frequency weights with the FFT log certificate. |
| [progression_boxes.py](../python/progression_boxes.py) | Compare critical-size frequency boxes, intervals, and subfield controls. |
| [rank_partitions.py](../python/rank_partitions.py) | Measure the exterior signs and localized eigenspaces at random weights. |
| [two_mark_frontier.py](../python/two_mark_frontier.py) | Enclose two-mark rank integrals using several linear Fourier LP costs. |
| [two_mark_geometry.py](../python/two_mark_geometry.py) | Compute the diagonal of the two-frequency projected Fourier polytopes. |

### Repository maintenance

Navigation, catalogue generation and maintenance tests.

| Source | Purpose |
| --- | --- |
| [brain_rotation.py](../scripts/brain_rotation.py) | Reserve one desktop-chat handoff per Paley coordinator, then register its successor. |
| [brain_watchdog.py](../scripts/brain_watchdog.py) | Gate new Paley assignments against the registered coordinator and MacOps samples. |
| [paley.py](../scripts/paley.py) | Browse and run published Paley Python tools. |
| [research_index.py](../scripts/research_index.py) | Summarize acceptance records and maintain the research navigation page. |
| [round_review.py](../scripts/round_review.py) | Record proof-plan changes and export justified research missions. |
| [shared_obligations.py](../scripts/shared_obligations.py) | Capture launch evidence and summarize prospective shared-obligation reviews. |
| [source_paths.py](../scripts/source_paths.py) | Resolve current and pre-move paths for the shared Python sources. |
| [test_brain_rotation.py](../tests/test_brain_rotation.py) | See the source file. |
| [test_brain_watchdog.py](../tests/test_brain_watchdog.py) | See the source file. |
| [test_python_tools.py](../tests/test_python_tools.py) | Exercise the published-code boundary and transparent program launcher. |
| [test_round_review.py](../tests/test_round_review.py) | Test coordinator assessments without changing any real research files. |

### Other published Python files

Published files awaiting a more specific functional classification.

| Source | Purpose |
| --- | --- |
| [round-135.py](../coordination/launchers/round-135.py) | Launch the three selected round-135 research calls with a bound before record. |
| [round-136.py](../coordination/launchers/round-136.py) | Launch the three selected round-136 research calls with a bound before record. |
| [round-137.py](../coordination/launchers/round-137.py) | Launch the three selected round-137 research calls with a bound before record. |
| [round-138-b2.py](../coordination/launchers/round-138-b2.py) | Retry the ordinary Round 138 research call after the first gateway returned 429. |
| [round-138-b3.py](../coordination/launchers/round-138-b3.py) | Retry the ordinary Round 138 research call with Astra after both Fable attempts. |
| [round-138.py](../coordination/launchers/round-138.py) | Launch the three selected round-138 research calls with a bound before record. |
| [round-139.py](../coordination/launchers/round-139.py) | Launch the three selected round-139 research calls with a bound before record. |
| [round-140.py](../coordination/launchers/round-140.py) | Launch the three selected round-140 research calls with a bound before record. |
| [round-141.py](../coordination/launchers/round-141.py) | Launch the three selected round-141 research calls with a bound before record. |
| [round-142.py](../coordination/launchers/round-142.py) | Launch the three selected round-142 research calls with a bound before record. |
| [round-143-translated-retry.py](../coordination/launchers/round-143-translated-retry.py) | Retry the unchanged round-143 translated mission with Astra after a gateway 429. |
| [round-143.py](../coordination/launchers/round-143.py) | Launch the three selected round-143 research calls with a bound before record. |
| [round-144.py](../coordination/launchers/round-144.py) | Launch the three selected round-144 research calls with a bound before record. |
| [round-145.py](../coordination/launchers/round-145.py) | Launch the three selected round-145 research calls with a bound before record. |
| [round-146.py](../coordination/launchers/round-146.py) | Launch the three selected round-146 research calls with a bound before record. |
| [round-147.py](../coordination/launchers/round-147.py) | Launch the three selected round-147 research calls with a bound before record. |
| [round-148.py](../coordination/launchers/round-148.py) | Launch the three selected round-148 research calls with a bound before record. |
| [round-149.py](../coordination/launchers/round-149.py) | Launch the three selected round-149 research calls with a bound before record. |
| [round-150.py](../coordination/launchers/round-150.py) | Launch the three selected round-150 research calls with a bound before record. |
| [round-151.py](../coordination/launchers/round-151.py) | Launch the three selected round-151 research calls with a bound before record. |
| [round-152.py](../coordination/launchers/round-152.py) | Launch the three selected round-152 research calls with a bound before record. |
| [round-153.py](../coordination/launchers/round-153.py) | Launch the three selected round-153 research calls with a bound before record. |
| [round-154.py](../coordination/launchers/round-154.py) | Launch the three selected round-154 research calls with a bound before record. |
| [round-155.py](../coordination/launchers/round-155.py) | Launch the three selected round-155 research calls with a bound before record. |
| [round-156.py](../coordination/launchers/round-156.py) | Launch the three selected round-156 research calls with a bound before record. |
| [round-157.py](../coordination/launchers/round-157.py) | Launch the three selected round-157 research calls with a bound before record. |
| [round-158.py](../coordination/launchers/round-158.py) | Launch the three selected round-158 research calls with a bound before record. |
| [round-159.py](../coordination/launchers/round-159.py) | Launch the three selected round-159 research calls with a bound before record. |
| [round-160.py](../coordination/launchers/round-160.py) | Launch the three selected round-160 research calls with a bound before record. |
| [round-161.py](../coordination/launchers/round-161.py) | Launch the three selected round-161 research calls with a bound before record. |
| [round-162.py](../coordination/launchers/round-162.py) | Launch the three selected round-162 research calls with a bound before record. |
| [round-163.py](../coordination/launchers/round-163.py) | Launch the three selected round-163 research calls with a bound before record. |
| [round-164.py](../coordination/launchers/round-164.py) | Launch the three selected round-164 research calls with a bound before record. |
| [round-165.py](../coordination/launchers/round-165.py) | Launch the three selected round-165 research calls with a bound before record. |
| [round-166.py](../coordination/launchers/round-166.py) | Launch the three selected round-166 research calls with a bound before record. |
| [round-167.py](../coordination/launchers/round-167.py) | Launch the three selected round-167 research calls with a bound before record. |
| [round-168.py](../coordination/launchers/round-168.py) | Launch the three selected round-168 research calls with a bound before record. |
| [round-169.py](../coordination/launchers/round-169.py) | Launch the three selected round-169 research calls with a bound before record. |
| [round-170.py](../coordination/launchers/round-170.py) | Launch the three selected round-170 research calls with a bound before record. |
| [round-171.py](../coordination/launchers/round-171.py) | Launch the three selected round-171 research calls with a bound before record. |
| [round-172.py](../coordination/launchers/round-172.py) | Launch the three selected round-172 research calls with a bound before record. |
| [round-173.py](../coordination/launchers/round-173.py) | Launch the three selected round-173 research calls with a bound before record. |
| [round-174.py](../coordination/launchers/round-174.py) | Launch the three selected round-174 research calls with a bound before record. |
| [round-175.py](../coordination/launchers/round-175.py) | Launch the three selected round-175 research calls with a bound before record. |
| [round-176.py](../coordination/launchers/round-176.py) | Launch the three selected round-176 research calls with a bound before record. |
| [round-177-b2.py](../coordination/launchers/round-177-b2.py) | Launch the three selected round-177 research calls with a bound before record. |
| [round-177.py](../coordination/launchers/round-177.py) | Launch the three selected round-177 research calls with a bound before record. |
| [round-178.py](../coordination/launchers/round-178.py) | Launch the three selected round-178 research calls with a bound before record. |
| [round-179.py](../coordination/launchers/round-179.py) | Launch the three selected round-179 research calls with a bound before record. |
| [round-180.py](../coordination/launchers/round-180.py) | Launch the three selected round-180 research calls with a bound before record. |
| [delayed-pinned-fourier-check.py](../coordination/roadmaps/delayed-pinned-fourier-check.py) | Screen a predetermined prime-aspect window without solving an LP. |
| [delayed-window-signed-sector-check.py](../coordination/roadmaps/delayed-window-signed-sector-check.py) | Finite checks of the signed sector split and the Walsh comparison orbit. |
| [delayed-window-zero-floor-transport-check.py](../coordination/roadmaps/delayed-window-zero-floor-transport-check.py) | Floating checks of the zero-floor transport identities on finite fields. |
| [ppower_theta_diagnostic.py](../coordination/roadmaps/ppower_theta_diagnostic.py) | Floating diagnostic (unreviewed): ordinary theta of both Paley localization |
| [triangle-rerooting-fourier-check.py](../coordination/roadmaps/triangle-rerooting-fourier-check.py) | Finite outward bounds for triangle-re-rooted Paley Fourier certificates. |

## Research-round archive

Round labels below come from filenames. They do not establish acceptance or proof status; consult the [acceptance-record index](../research/README.md) and the associated notes.

| Round | Scripts |
| --- | --- |
| 220 | [paley-220-audit-cap.py](../research/paley-220-audit-cap.py), [paley-220-audit-dual.py](../research/paley-220-audit-dual.py), [paley-220-audit-final-checks.py](../research/paley-220-audit-final-checks.py), [paley-220-audit-independent.py](../research/paley-220-audit-independent.py), [paley-220-audit-subgroups.py](../research/paley-220-audit-subgroups.py), [paley-220-audit-tables.py](../research/paley-220-audit-tables.py), [paley-220-pair-spread-census-audit.py](../research/paley-220-pair-spread-census-audit.py), [paley-220-pair-spread-census-extended.py](../research/paley-220-pair-spread-census-extended.py), [paley-220-pair-spread-census-lp.py](../research/paley-220-pair-spread-census-lp.py), [paley-220-pair-spread-census-orbit.py](../research/paley-220-pair-spread-census-orbit.py), [paley-220-pair-spread-census-structure.py](../research/paley-220-pair-spread-census-structure.py), [paley-220-pair-spread-census-summary.py](../research/paley-220-pair-spread-census-summary.py), [paley-220-pair-spread-proof-capped.py](../research/paley-220-pair-spread-proof-capped.py), [paley-220-pair-spread-proof-checks.py](../research/paley-220-pair-spread-proof-checks.py), [paley-220-pair-spread-proof-cocliques.py](../research/paley-220-pair-spread-proof-cocliques.py), [paley-220-pair-spread-proof-profile.py](../research/paley-220-pair-spread-proof-profile.py) |
| 219 | [paley-219-audit-compare.py](../research/paley-219-audit-compare.py), [paley-219-audit-orbit.py](../research/paley-219-audit-orbit.py), [paley-219-audit-root.py](../research/paley-219-audit-root.py), [paley-219-audit-tables.py](../research/paley-219-audit-tables.py), [paley-219-mass-trajectory-analyse.py](../research/paley-219-mass-trajectory-analyse.py), [paley-219-mass-trajectory-long.py](../research/paley-219-mass-trajectory-long.py), [paley-219-mass-trajectory-run.py](../research/paley-219-mass-trajectory-run.py), [paley-219-zero-floor-proof-checks.py](../research/paley-219-zero-floor-proof-checks.py), [paley-219-zero-floor-proof-schur.py](../research/paley-219-zero-floor-proof-schur.py) |
| 218 | [paley-218-audit-compare.py](../research/paley-218-audit-compare.py), [paley-218-audit-recompute.py](../research/paley-218-audit-recompute.py), [paley-218-audit-unpinned.py](../research/paley-218-audit-unpinned.py), [paley-218-tail-prime-adjoint.py](../research/paley-218-tail-prime-adjoint.py), [paley-218-tail-scaling-run.py](../research/paley-218-tail-scaling-run.py), [paley-218-tail-scaling-summary.py](../research/paley-218-tail-scaling-summary.py), [paley-218-tail-scaling-verify.py](../research/paley-218-tail-scaling-verify.py), [paley-218-tail-scaling-walsh.py](../research/paley-218-tail-scaling-walsh.py) |
| 217 | [paley-217-audit-independent.py](../research/paley-217-audit-independent.py), [paley-217-paired-tail-check.py](../research/paley-217-paired-tail-check.py) |
| 216 | [paley-216-antipodal-controls.py](../research/paley-216-antipodal-controls.py), [paley-216-audit-independent.py](../research/paley-216-audit-independent.py) |
| 215 | [paley-215-audit-inertia.py](../research/paley-215-audit-inertia.py), [paley-215-quotient-controls.py](../research/paley-215-quotient-controls.py) |
| 214 | [paley-214-audit-independent.py](../research/paley-214-audit-independent.py), [paley-214-quadratic-occupancy.py](../research/paley-214-quadratic-occupancy.py) |
| 213 | [paley-213-audit-independent.py](../research/paley-213-audit-independent.py), [paley-213-translated-check.py](../research/paley-213-translated-check.py) |
| 212 | [paley-212-audit-independent.py](../research/paley-212-audit-independent.py), [paley-212-tail-counts.py](../research/paley-212-tail-counts.py) |
| 211 | [paley-211-audit-exact.py](../research/paley-211-audit-exact.py), [paley-211-weighted-check.py](../research/paley-211-weighted-check.py) |
| 210 | [paley-210-audit-replay.py](../research/paley-210-audit-replay.py), [paley-210-coset-controls.py](../research/paley-210-coset-controls.py) |
| 209 | [paley-209-audit-algebra.py](../research/paley-209-audit-algebra.py), [paley-209-audit-fields.py](../research/paley-209-audit-fields.py), [paley-209-subgroup-check.py](../research/paley-209-subgroup-check.py), [paley-209-subgroup-hankel.py](../research/paley-209-subgroup-hankel.py) |
| 208 | [paley-208-audit-check.py](../research/paley-208-audit-check.py), [paley-208-clique-check.py](../research/paley-208-clique-check.py) |
| 207 | [paley-207-audit-check.py](../research/paley-207-audit-check.py), [paley-207-codegree-check.py](../research/paley-207-codegree-check.py) |
| 206 | [paley-206-audit-check.py](../research/paley-206-audit-check.py), [paley-206-clique-check.py](../research/paley-206-clique-check.py) |
| 205 | [paley-205-audit-spectral.py](../research/paley-205-audit-spectral.py), [paley-205-conflict-check.py](../research/paley-205-conflict-check.py), [paley-205-isolated-corners.py](../research/paley-205-isolated-corners.py), [paley-205-isolated-modes.py](../research/paley-205-isolated-modes.py), [paley-205-isolated-overlap.py](../research/paley-205-isolated-overlap.py), [paley-205-isolated-saturation.py](../research/paley-205-isolated-saturation.py) |
| 204 | [paley-204-audit-matching.py](../research/paley-204-audit-matching.py), [paley-204-matching-check.py](../research/paley-204-matching-check.py) |
| 203 | [paley-203-audit-fibres.py](../research/paley-203-audit-fibres.py), [paley-203-fibres-check.py](../research/paley-203-fibres-check.py) |
| 202 | [paley-202-audit-support.py](../research/paley-202-audit-support.py), [paley-202-support-check.py](../research/paley-202-support-check.py) |
| 201 | [paley-201-audit-check.py](../research/paley-201-audit-check.py), [paley-201-codegree-check.py](../research/paley-201-codegree-check.py) |
| 200 | [paley-200-audit-check.py](../research/paley-200-audit-check.py), [paley-200-audit-lp.py](../research/paley-200-audit-lp.py), [paley-200-hoffman-check.py](../research/paley-200-hoffman-check.py) |
| 199 | [paley-199-audit-check.py](../research/paley-199-audit-check.py), [paley-199-audit-corners.py](../research/paley-199-audit-corners.py), [paley-199-sparse-check.py](../research/paley-199-sparse-check.py) |
| 198 | [paley-198-audit-check.py](../research/paley-198-audit-check.py), [paley-198-projectors-check.py](../research/paley-198-projectors-check.py) |
| 197 | [paley-197-audit-controls.py](../research/paley-197-audit-controls.py), [paley-197-audit-records.py](../research/paley-197-audit-records.py), [paley-197-audit-summary.py](../research/paley-197-audit-summary.py), [paley-197-parity-check.py](../research/paley-197-parity-check.py), [paley-197-parity-records.py](../research/paley-197-parity-records.py) |
| 196 | [paley-196-audit-core.py](../research/paley-196-audit-core.py), [paley-196-audit-e9e13.py](../research/paley-196-audit-e9e13.py), [paley-196-audit-models.py](../research/paley-196-audit-models.py), [paley-196-audit-paley.py](../research/paley-196-audit-paley.py), [paley-196-e9e13-analyze.py](../research/paley-196-e9e13-analyze.py), [paley-196-e9e13-compute.py](../research/paley-196-e9e13-compute.py), [paley-196-l2nec-core.py](../research/paley-196-l2nec-core.py), [paley-196-l2nec-models.py](../research/paley-196-l2nec-models.py), [paley-196-l2nec-norms.py](../research/paley-196-l2nec-norms.py), [paley-196-l2nec-parity.py](../research/paley-196-l2nec-parity.py), [paley-196-l2nec-reduction-check.py](../research/paley-196-l2nec-reduction-check.py), [paley-196-l2nec-seesaw-check.py](../research/paley-196-l2nec-seesaw-check.py), [paley-196-l2nec-tables.py](../research/paley-196-l2nec-tables.py) |
| 195 | [paley-195-audit-clique.py](../research/paley-195-audit-clique.py), [paley-195-audit-lcrit.py](../research/paley-195-audit-lcrit.py), [paley-195-audit-model.py](../research/paley-195-audit-model.py), [paley-195-audit-nsscan.py](../research/paley-195-audit-nsscan.py), [paley-195-audit-oldns.py](../research/paley-195-audit-oldns.py), [paley-195-audit-primes.py](../research/paley-195-audit-primes.py), [paley-195-audit-stats.py](../research/paley-195-audit-stats.py), [paley-195-audit-whp.py](../research/paley-195-audit-whp.py), [paley-195-lcrit-analyze.py](../research/paley-195-lcrit-analyze.py), [paley-195-lcrit-compute.py](../research/paley-195-lcrit-compute.py), [paley-195-lcrit-squares-minus-set.py](../research/paley-195-lcrit-squares-minus-set.py), [paley-195-nsscan-analysis.py](../research/paley-195-nsscan-analysis.py), [paley-195-nsscan-field.py](../research/paley-195-nsscan-field.py), [paley-195-nsscan-theta.py](../research/paley-195-nsscan-theta.py), [paley-195-nsscan-verify.py](../research/paley-195-nsscan-verify.py), [paley-195-whp-candidates.py](../research/paley-195-whp-candidates.py), [paley-195-whp-cliquecheck.py](../research/paley-195-whp-cliquecheck.py), [paley-195-whp-lp.py](../research/paley-195-whp-lp.py), [paley-195-whp-stepanov.py](../research/paley-195-whp-stepanov.py) |
| 194 | [paley-194-audit-arith.py](../research/paley-194-audit-arith.py), [paley-194-audit-bracket.py](../research/paley-194-audit-bracket.py), [paley-194-audit-cross.py](../research/paley-194-audit-cross.py), [paley-194-audit-pscan.py](../research/paley-194-audit-pscan.py), [paley-194-audit-runs.py](../research/paley-194-audit-runs.py), [paley-194-audit-theta.py](../research/paley-194-audit-theta.py), [paley-194-inventory-extract.py](../research/paley-194-inventory-extract.py), [paley-194-inventory-normone-check.py](../research/paley-194-inventory-normone-check.py), [paley-194-nsuniv-field.py](../research/paley-194-nsuniv-field.py), [paley-194-nsuniv-table.py](../research/paley-194-nsuniv-table.py), [paley-194-nsuniv-theta.py](../research/paley-194-nsuniv-theta.py), [paley-194-pscan-analyze.py](../research/paley-194-pscan-analyze.py), [paley-194-pscan-certify.py](../research/paley-194-pscan-certify.py), [paley-194-pscan-scan.py](../research/paley-194-pscan-scan.py), [paley-194-purity-checks.py](../research/paley-194-purity-checks.py) |
| 193 | [paley-193-audit-ssstar.py](../research/paley-193-audit-ssstar.py), [paley-193-review-checks.py](../research/paley-193-review-checks.py), [paley-193-ssstar-checks.py](../research/paley-193-ssstar-checks.py) |
| 192 | [paley-192-audit-check.py](../research/paley-192-audit-check.py), [paley-192-vertex-exponents.py](../research/paley-192-vertex-exponents.py), [paley-192-vertex-models.py](../research/paley-192-vertex-models.py), [paley-192-vertex-sharp-search.py](../research/paley-192-vertex-sharp-search.py) |
| 191 | [paley-191-assembly-exponents.py](../research/paley-191-assembly-exponents.py), [paley-191-assembly-models.py](../research/paley-191-assembly-models.py), [paley-191-audit-check.py](../research/paley-191-audit-check.py), [paley-191-gpsub-checks.py](../research/paley-191-gpsub-checks.py), [paley-191-mwsector-exact.py](../research/paley-191-mwsector-exact.py), [paley-191-mwsector-exponents.py](../research/paley-191-mwsector-exponents.py), [paley-191-mwsector-models.py](../research/paley-191-mwsector-models.py) |
| 190 | [paley-190-audit-check.py](../research/paley-190-audit-check.py), [paley-190-gplit-exponents.py](../research/paley-190-gplit-exponents.py), [paley-190-nc-exponents.py](../research/paley-190-nc-exponents.py), [paley-190-nc-gpclique.py](../research/paley-190-nc-gpclique.py), [paley-190-nc-identity.py](../research/paley-190-nc-identity.py), [paley-190-stock-exponents.py](../research/paley-190-stock-exponents.py) |
| 189 | [paley-189-audit-cold-check.py](../research/paley-189-audit-cold-check.py), [paley-189-audit-t0-check.py](../research/paley-189-audit-t0-check.py), [paley-189-cold-aggregate-explore.py](../research/paley-189-cold-aggregate-explore.py), [paley-189-cold-common.py](../research/paley-189-cold-common.py), [paley-189-cold-explore.py](../research/paley-189-cold-explore.py), [paley-189-cold-nonseed-certify.py](../research/paley-189-cold-nonseed-certify.py), [paley-189-cold-seed-certify.py](../research/paley-189-cold-seed-certify.py), [paley-189-t0-exact.py](../research/paley-189-t0-exact.py), [paley-189-t0-exponents.py](../research/paley-189-t0-exponents.py), [paley-189-t0-models.py](../research/paley-189-t0-models.py) |
| 188 | [paley-188-audit-bpp-check.py](../research/paley-188-audit-bpp-check.py), [paley-188-audit-cold-check.py](../research/paley-188-audit-cold-check.py), [paley-188-bpp-exponents.py](../research/paley-188-bpp-exponents.py), [paley-188-bpp-models.py](../research/paley-188-bpp-models.py), [paley-188-cold-sup-growth-certify.py](../research/paley-188-cold-sup-growth-certify.py), [paley-188-cold-sup-growth-explore.py](../research/paley-188-cold-sup-growth-explore.py) |
| 187 | [paley-187-audit-cold-check.py](../research/paley-187-audit-cold-check.py), [paley-187-audit-pair-check.py](../research/paley-187-audit-pair-check.py), [paley-187-cold-bword-fit.py](../research/paley-187-cold-bword-fit.py), [paley-187-cold-bword-rows.py](../research/paley-187-cold-bword-rows.py), [paley-187-cold-constants.py](../research/paley-187-cold-constants.py), [paley-187-pair-exponents.py](../research/paley-187-pair-exponents.py), [paley-187-pair-lemma-check.py](../research/paley-187-pair-lemma-check.py), [paley-187-pair-models.py](../research/paley-187-pair-models.py) |
| 186 | [paley-186-audit-cold-check.py](../research/paley-186-audit-cold-check.py), [paley-186-audit-supc-check.py](../research/paley-186-audit-supc-check.py), [paley-186-cold-hybrid-constants.py](../research/paley-186-cold-hybrid-constants.py), [paley-186-cold-hybrid-witness.py](../research/paley-186-cold-hybrid-witness.py), [paley-186-supc-exponents.py](../research/paley-186-supc-exponents.py), [paley-186-supc-mixed-check.py](../research/paley-186-supc-mixed-check.py) |
| 185 | [paley-185-audit-band-check.py](../research/paley-185-audit-band-check.py), [paley-185-audit-cold-check.py](../research/paley-185-audit-cold-check.py), [paley-185-band-exponents.py](../research/paley-185-band-exponents.py), [paley-185-band-models.py](../research/paley-185-band-models.py), [paley-185-cold-bruteforce.py](../research/paley-185-cold-bruteforce.py), [paley-185-cold-depth5-evidence.py](../research/paley-185-cold-depth5-evidence.py), [paley-185-cold-model.py](../research/paley-185-cold-model.py), [paley-185-cold-physical-gram.py](../research/paley-185-cold-physical-gram.py), [paley-185-cold-picard-leaves.py](../research/paley-185-cold-picard-leaves.py), [paley-185-cold-tails.py](../research/paley-185-cold-tails.py) |
| 184 | [paley-184-audit-cold-check.py](../research/paley-184-audit-cold-check.py), [paley-184-audit-ordinary-check.py](../research/paley-184-audit-ordinary-check.py), [paley-184-cold-h-rest-diagnostic.py](../research/paley-184-cold-h-rest-diagnostic.py), [paley-184-cold-h1-bruteforce.py](../research/paley-184-cold-h1-bruteforce.py), [paley-184-cold-h1-product-ratio.py](../research/paley-184-cold-h1-product-ratio.py), [paley-184-energy-search.py](../research/paley-184-energy-search.py), [paley-184-energy-subgroup.py](../research/paley-184-energy-subgroup.py), [paley-184-rowmass-exponents.py](../research/paley-184-rowmass-exponents.py), [paley-184-rowmass-models.py](../research/paley-184-rowmass-models.py), [paley-184-rowmass-sector-trend.py](../research/paley-184-rowmass-sector-trend.py), [paley-184-rowmass-square-control.py](../research/paley-184-rowmass-square-control.py) |
| 183 | [paley-183-audit-cold-check.py](../research/paley-183-audit-cold-check.py), [paley-183-audit-fibre-check.py](../research/paley-183-audit-fibre-check.py), [paley-183-audit-rowdel-check.py](../research/paley-183-audit-rowdel-check.py), [paley-183-cold-h-picard-diagnostic.py](../research/paley-183-cold-h-picard-diagnostic.py), [paley-183-cold-seed-taylor-bruteforce.py](../research/paley-183-cold-seed-taylor-bruteforce.py), [paley-183-cold-seed-taylor-power.py](../research/paley-183-cold-seed-taylor-power.py), [paley-183-fibre-identity-check.py](../research/paley-183-fibre-identity-check.py), [paley-183-fibre-models.py](../research/paley-183-fibre-models.py), [paley-183-fibre-subgroup-energy.py](../research/paley-183-fibre-subgroup-energy.py), [paley-183-rowdel-trace.py](../research/paley-183-rowdel-trace.py) |
| 182 | [paley-182-audit-cold-check.py](../research/paley-182-audit-cold-check.py), [paley-182-audit-opnorm-check.py](../research/paley-182-audit-opnorm-check.py), [paley-182-audit-shifted-energy-check.py](../research/paley-182-audit-shifted-energy-check.py), [paley-182-cold-criterion-check.py](../research/paley-182-cold-criterion-check.py), [paley-182-cold-fixedpoint-diagnostic.py](../research/paley-182-cold-fixedpoint-diagnostic.py), [paley-182-cold-seed-power-check.py](../research/paley-182-cold-seed-power-check.py), [paley-182-opnorm-identities.py](../research/paley-182-opnorm-identities.py), [paley-182-opnorm-models.py](../research/paley-182-opnorm-models.py), [paley-182-shifted-energy-exponents.py](../research/paley-182-shifted-energy-exponents.py), [paley-182-shifted-energy-logint.py](../research/paley-182-shifted-energy-logint.py), [paley-182-shifted-energy-rowpair-check.py](../research/paley-182-shifted-energy-rowpair-check.py) |
| 181 | [paley-181-audit-cold-constants-check.py](../research/paley-181-audit-cold-constants-check.py), [paley-181-audit-first-mass-check.py](../research/paley-181-audit-first-mass-check.py), [paley-181-audit-one-match-check.py](../research/paley-181-audit-one-match-check.py), [paley-181-cold-kantorovich-check.py](../research/paley-181-cold-kantorovich-check.py), [paley-181-cold-leading-ranks-check.py](../research/paley-181-cold-leading-ranks-check.py), [paley-181-cold-seed-price-check.py](../research/paley-181-cold-seed-price-check.py), [paley-181-first-mass-check.py](../research/paley-181-first-mass-check.py), [paley-181-one-match-identity-check.py](../research/paley-181-one-match-identity-check.py), [paley-181-one-match-saturation-exponents.py](../research/paley-181-one-match-saturation-exponents.py) |
| 180 | [paley-180-J-exact-check.py](../research/paley-180-J-exact-check.py), [paley-180-J-normal-form-check.py](../research/paley-180-J-normal-form-check.py), [paley-180-J-row-fibre-check.py](../research/paley-180-J-row-fibre-check.py), [paley-180-audit-J-check.py](../research/paley-180-audit-J-check.py), [paley-180-audit-constants-check.py](../research/paley-180-audit-constants-check.py), [paley-180-audit-incidence-check.py](../research/paley-180-audit-incidence-check.py) |
| 179 | [paley-179-exact-check.py](../research/paley-179-exact-check.py) |
| 178 | [paley-178-exact-check.py](../research/paley-178-exact-check.py) |
| 177 | [paley-177-exact-check.py](../research/paley-177-exact-check.py) |
| 176 | [ordinary-rational-fiber-176-check.py](../research/ordinary-rational-fiber-176-check.py) |
| 174 | [cold-first-prefix-step-174-check.py](../research/cold-first-prefix-step-174-check.py) |
| 173 | [ordinary-full-diagonal-two-pin-173-check.py](../research/ordinary-full-diagonal-two-pin-173-check.py) |
| 172 | [ordinary-full-diagonal-affine-172-check.py](../research/ordinary-full-diagonal-affine-172-check.py) |
| 171 | [cold-two-remainder-seed-unit-171-check.py](../research/cold-two-remainder-seed-unit-171-check.py), [ordinary-affine-line-energy-171-check.py](../research/ordinary-affine-line-energy-171-check.py) |
| 170 | [cold-linear-remainder-seed-harmonic-170-check.py](../research/cold-linear-remainder-seed-harmonic-170-check.py) |
| 169 | [ordinary-one-match-twisted-physical-169-check.py](../research/ordinary-one-match-twisted-physical-169-check.py) |
| 159 | [cold-actual-H-scalar-units-159-check.py](../research/cold-actual-H-scalar-units-159-check.py) |
| 158 | [cold-rank-three-quartic-ledger-158-check.py](../research/cold-rank-three-quartic-ledger-158-check.py) |
| 157 | [cold-rank-three-common-labels-157-check.py](../research/cold-rank-three-common-labels-157-check.py) |
| 156 | [cold-rank-three-unit-composition-156-check.py](../research/cold-rank-three-unit-composition-156-check.py) |
| 155 | [cold-legendre-unit-return-155-check.py](../research/cold-legendre-unit-return-155-check.py) |
| 154 | [cold-other-center-matched-154-check.py](../research/cold-other-center-matched-154-check.py) |
| 153 | [cold-three-center-composition-153-check.py](../research/cold-three-center-composition-153-check.py) |
| 152 | [cold-W-all-order-return-152-check.py](../research/cold-W-all-order-return-152-check.py), [cold-three-center-152-check.py](../research/cold-three-center-152-check.py) |
| 151 | [cold-leading-W-square-151-check.py](../research/cold-leading-W-square-151-check.py) |
| 150 | [cold-signed-legendre-omission-150-check.py](../research/cold-signed-legendre-omission-150-check.py) |
| 149 | [cold-two-center-omitted-envelope-149-check.py](../research/cold-two-center-omitted-envelope-149-check.py) |
| 148 | [cold-higher-legendre-step-148-check.py](../research/cold-higher-legendre-step-148-check.py) |
| 147 | [cold-first-omitted-envelope-147-check.py](../research/cold-first-omitted-envelope-147-check.py) |
| 146 | [cold-actual-legendre-amplitude-146-check.py](../research/cold-actual-legendre-amplitude-146-check.py) |
| 145 | [cold-jacobi-linear-legendre-145-check.py](../research/cold-jacobi-linear-legendre-145-check.py) |
| 137 | [cold-linear-split-137-check.py](../research/cold-linear-split-137-check.py) |
| 136 | [cold-resummed-136-check.py](../research/cold-resummed-136-check.py) |
| 135 | [cold-remainder-135-check.py](../research/cold-remainder-135-check.py) |
| 134 | [cold-pure-seed-134-check.py](../research/cold-pure-seed-134-check.py) |
| 133 | [cold-seed-packet-133-check.py](../research/cold-seed-packet-133-check.py) |
| 131 | [cold-positive-block-131-check.py](../research/cold-positive-block-131-check.py) |
| 130 | [cold-combined-height-130-check.py](../research/cold-combined-height-130-check.py) |
| 102 | [astra-cubic-102-check.py](../research/astra-cubic-102-check.py), [astra-prior-102-check.py](../research/astra-prior-102-check.py), [astra-resolvent-102-check.py](../research/astra-resolvent-102-check.py) |
| 101 | [astra-marked-101-check.py](../research/astra-marked-101-check.py), [astra-price-101-check.py](../research/astra-price-101-check.py), [astra-rank-101-check.py](../research/astra-rank-101-check.py), [prior-minority-101-check.py](../research/prior-minority-101-check.py) |
| 100 | [astra-mixed-100-check.py](../research/astra-mixed-100-check.py), [astra-return-100-check.py](../research/astra-return-100-check.py), [astra-root-100-check.py](../research/astra-root-100-check.py), [quotient-soft-100-check.py](../research/quotient-soft-100-check.py) |
| 99 | [astra-cold-99-check.py](../research/astra-cold-99-check.py), [astra-quotient-99-check.py](../research/astra-quotient-99-check.py), [astra-rotate-99-check.py](../research/astra-rotate-99-check.py), [schur-newton-99-check.py](../research/schur-newton-99-check.py) |
| 98 | [astra-cuts-98-check.py](../research/astra-cuts-98-check.py), [astra-exit-98-check.py](../research/astra-exit-98-check.py), [astra-quotient-98-check.py](../research/astra-quotient-98-check.py), [newton-boundary-98-check.py](../research/newton-boundary-98-check.py), [newton-contour-98-check.py](../research/newton-contour-98-check.py) |
| 97 | [astra-incoming-97-check.py](../research/astra-incoming-97-check.py), [astra-prefix-97-check.py](../research/astra-prefix-97-check.py), [astra-signed-97-check.py](../research/astra-signed-97-check.py), [same-floor-97-check.py](../research/same-floor-97-check.py) |
| 96 | [astra-count-96-check.py](../research/astra-count-96-check.py), [astra-fiber-96-check.py](../research/astra-fiber-96-check.py), [astra-paired-96-check.py](../research/astra-paired-96-check.py), [shifted-resolvent-96-check.py](../research/shifted-resolvent-96-check.py) |
| 95 | [astra-depth-95-check.py](../research/astra-depth-95-check.py), [astra-recur-95-check.py](../research/astra-recur-95-check.py), [astra-tie-95-check.py](../research/astra-tie-95-check.py), [cap-blocks-95-check.py](../research/cap-blocks-95-check.py) |
| 94 | [astra-center-94-check.py](../research/astra-center-94-check.py), [astra-minors-94-check.py](../research/astra-minors-94-check.py), [astra-quotient-94-check.py](../research/astra-quotient-94-check.py), [cap-curvature-94-check.py](../research/cap-curvature-94-check.py) |
| 93 | [astra-coset-93-check.py](../research/astra-coset-93-check.py), [astra-deleted-93-check.py](../research/astra-deleted-93-check.py), [astra-minors-93-check.py](../research/astra-minors-93-check.py), [rotated-cap-93-check.py](../research/rotated-cap-93-check.py) |
| 92 | [astra-height-92-check.py](../research/astra-height-92-check.py), [astra-price-92-check.py](../research/astra-price-92-check.py), [astra-velocity-92-check.py](../research/astra-velocity-92-check.py), [cap-sweep-92-check.py](../research/cap-sweep-92-check.py) |
| 91 | [astra-contact-91-check.py](../research/astra-contact-91-check.py), [astra-discount-91-check.py](../research/astra-discount-91-check.py), [astra-fiber-91-check.py](../research/astra-fiber-91-check.py), [real-two-marks-91-check.py](../research/real-two-marks-91-check.py) |
| 90 | [astra-affine-90-check.py](../research/astra-affine-90-check.py), [astra-column-90-check.py](../research/astra-column-90-check.py), [astra-dual-90-check.py](../research/astra-dual-90-check.py), [clipped-signs-90-check.py](../research/clipped-signs-90-check.py) |
| 89 | [astra-linear-89-check.py](../research/astra-linear-89-check.py), [astra-quartic-89-check.py](../research/astra-quartic-89-check.py), [astra-tails-89-check.py](../research/astra-tails-89-check.py), [real-phase-projection-89-check.py](../research/real-phase-projection-89-check.py) |
| 88 | [astra-matched-88-check.py](../research/astra-matched-88-check.py), [astra-persistent-88-check.py](../research/astra-persistent-88-check.py), [astra-source-88-check.py](../research/astra-source-88-check.py), [physical-two-floor-88-check.py](../research/physical-two-floor-88-check.py) |
| 87 | [astra-diffuse-87-check.py](../research/astra-diffuse-87-check.py), [astra-forced-87-check.py](../research/astra-forced-87-check.py), [astra-terminal-87-check.py](../research/astra-terminal-87-check.py) |
| 86 | [astra-fibers-86-check.py](../research/astra-fibers-86-check.py), [astra-leverage-86-check.py](../research/astra-leverage-86-check.py), [astra-phase-86-check.py](../research/astra-phase-86-check.py) |
| 85 | [astra-compression-85-check.py](../research/astra-compression-85-check.py), [astra-cubic-85-check.py](../research/astra-cubic-85-check.py), [astra-overflow-85-check.py](../research/astra-overflow-85-check.py) |
| 84 | [astra-capacity-84-check.py](../research/astra-capacity-84-check.py), [astra-complement-84-check.py](../research/astra-complement-84-check.py), [astra-imaginary-84-check.py](../research/astra-imaginary-84-check.py) |
| 83 | [astra-average-83-check.py](../research/astra-average-83-check.py), [astra-direction-83-check.py](../research/astra-direction-83-check.py), [astra-direction-83-invariant.py](../research/astra-direction-83-invariant.py), [astra-split-83-check.py](../research/astra-split-83-check.py) |
| 82 | [astra-adjoint-82-check.py](../research/astra-adjoint-82-check.py), [astra-adjoint-82-homotopy-check.py](../research/astra-adjoint-82-homotopy-check.py), [astra-optimal-82-check.py](../research/astra-optimal-82-check.py) |
| 81 | [astra-cover-81-check.py](../research/astra-cover-81-check.py), [astra-mixed-81-check.py](../research/astra-mixed-81-check.py) |
| 80 | [astra-dissipation-80-check.py](../research/astra-dissipation-80-check.py), [astra-surviving-80-check.py](../research/astra-surviving-80-check.py) |
| 79 | [astra-excess-79-check.py](../research/astra-excess-79-check.py) |
| 78 | [astra-height-78-check.py](../research/astra-height-78-check.py) |
| 77 | [astra-newton-77-check.py](../research/astra-newton-77-check.py), [astra-schur-77-check.py](../research/astra-schur-77-check.py) |
| 76 | [astra-masked-76-check.py](../research/astra-masked-76-check.py), [astra-predictor-76-check.py](../research/astra-predictor-76-check.py) |
| 75 | [astra-fourth-75-check.py](../research/astra-fourth-75-check.py), [astra-quotient-75-check.py](../research/astra-quotient-75-check.py) |
| 74 | [astra-cap-74-check.py](../research/astra-cap-74-check.py) |
| 72 | [astra-arities-72-check.py](../research/astra-arities-72-check.py), [astra-face-72-check.py](../research/astra-face-72-check.py) |
| 71 | [astra-histories-71-check.py](../research/astra-histories-71-check.py), [astra-histories-71-escape.py](../research/astra-histories-71-escape.py), [translated-caps-71-check.py](../research/translated-caps-71-check.py) |
| 70 | [astra-direction-70-check.py](../research/astra-direction-70-check.py), [astra-new-sectors-70-check.py](../research/astra-new-sectors-70-check.py), [paired-windows-70-check.py](../research/paired-windows-70-check.py) |
| 69 | [astra-forced-69-check.py](../research/astra-forced-69-check.py), [astra-unary-69-base.py](../research/astra-unary-69-base.py), [astra-unary-69-check.py](../research/astra-unary-69-check.py), [astra-unary-69-prices.py](../research/astra-unary-69-prices.py), [astra-unary-69-sector.py](../research/astra-unary-69-sector.py), [timed-pinning-69-check.py](../research/timed-pinning-69-check.py) |
| 68 | [astra-nonlinear-68-check.py](../research/astra-nonlinear-68-check.py), [astra-nonlinear-68-periodic.py](../research/astra-nonlinear-68-periodic.py), [astra-nonlinear-68-probe.py](../research/astra-nonlinear-68-probe.py), [shifted-groups-68-check.py](../research/shifted-groups-68-check.py) |
| 67 | [astra-rank-six-67-check.py](../research/astra-rank-six-67-check.py), [astra-rank-six-67-linear.py](../research/astra-rank-six-67-linear.py) |
| 66 | [astra-shifted-66-check.py](../research/astra-shifted-66-check.py), [astra-shifted-66-collision.py](../research/astra-shifted-66-collision.py), [terminal-step-66-check.py](../research/terminal-step-66-check.py) |
| 65 | [astra-charged-65-check.py](../research/astra-charged-65-check.py), [astra-joint-65-check.py](../research/astra-joint-65-check.py) |
| 64 | [astra-coupling-64-check.py](../research/astra-coupling-64-check.py), [astra-joint-64-check.py](../research/astra-joint-64-check.py), [astra-joint-64-probe.py](../research/astra-joint-64-probe.py), [mean-energy-64-check.py](../research/mean-energy-64-check.py) |
| 63 | [astra-global-63-check.py](../research/astra-global-63-check.py), [astra-legendre-63-check.py](../research/astra-legendre-63-check.py), [astra-legendre-63-probe.py](../research/astra-legendre-63-probe.py), [true-spill-63-check.py](../research/true-spill-63-check.py) |
| 62 | [astra-primitive-62-check.py](../research/astra-primitive-62-check.py), [astra-weighted-62-check.py](../research/astra-weighted-62-check.py) |
| 61 | [astra-charged-61-check.py](../research/astra-charged-61-check.py), [astra-mixed-61-check.py](../research/astra-mixed-61-check.py), [astra-mixed-61-probe.py](../research/astra-mixed-61-probe.py) |
| 60 | [astra-halfturn-60-check.py](../research/astra-halfturn-60-check.py), [astra-rankeight-60-check.py](../research/astra-rankeight-60-check.py), [signed-compact-60-check.py](../research/signed-compact-60-check.py) |
| 59 | [astra-crossnode-59-check.py](../research/astra-crossnode-59-check.py), [astra-flow-59-check.py](../research/astra-flow-59-check.py), [compact-variance-59-check.py](../research/compact-variance-59-check.py), [two-node-groups-59-check.py](../research/two-node-groups-59-check.py) |
| 58 | [astra-jointface-58-check.py](../research/astra-jointface-58-check.py), [astra-ranknext-58-check.py](../research/astra-ranknext-58-check.py), [astra-ranknext-58-probe.py](../research/astra-ranknext-58-probe.py), [distinguished-positive-58-check.py](../research/distinguished-positive-58-check.py) |
| 57 | [astra-face-57-check.py](../research/astra-face-57-check.py), [astra-rankfour-57-check.py](../research/astra-rankfour-57-check.py), [astra-rankfour-57-probe.py](../research/astra-rankfour-57-probe.py), [weighted-arithmetic-57-check.py](../research/weighted-arithmetic-57-check.py), [weighted-positive-57-check.py](../research/weighted-positive-57-check.py) |
| 56 | [astra-rankthree-56-check.py](../research/astra-rankthree-56-check.py), [astra-rankthree-56-probe.py](../research/astra-rankthree-56-probe.py), [astra-tail-56-check.py](../research/astra-tail-56-check.py), [centered-positive-56-check.py](../research/centered-positive-56-check.py), [rank-four-arithmetic-56-check.py](../research/rank-four-arithmetic-56-check.py) |
| 55 | [astra-rankthree-55-check.py](../research/astra-rankthree-55-check.py), [astra-translated-55-check.py](../research/astra-translated-55-check.py), [rank-four-positive-55-check.py](../research/rank-four-positive-55-check.py) |
| 54 | [astra-face-54-check.py](../research/astra-face-54-check.py), [astra-signed-54-check.py](../research/astra-signed-54-check.py), [nested-positive-54-check.py](../research/nested-positive-54-check.py) |
| 53 | [astra-histogram-53-check.py](../research/astra-histogram-53-check.py), [astra-tail-53-check.py](../research/astra-tail-53-check.py), [marked-domain-53-check.py](../research/marked-domain-53-check.py) |
| 52 | [astra-feedback-52-check.py](../research/astra-feedback-52-check.py), [astra-transport-52-check.py](../research/astra-transport-52-check.py), [prime-increments-52-check.py](../research/prime-increments-52-check.py) |
| 51 | [astra-late-51-check.py](../research/astra-late-51-check.py), [astra-warm-51-check.py](../research/astra-warm-51-check.py), [marked-affinity-51-check.py](../research/marked-affinity-51-check.py) |
| 50 | [astra-coupling-50-check.py](../research/astra-coupling-50-check.py), [astra-ref-50-check.py](../research/astra-ref-50-check.py), [reference-curvature-50-check.py](../research/reference-curvature-50-check.py) |
| 49 | [astra-drift-49-check.py](../research/astra-drift-49-check.py), [astra-odd-49-check.py](../research/astra-odd-49-check.py), [paired-trial-49-check.py](../research/paired-trial-49-check.py) |
| 48 | [astra-coset-48-check.py](../research/astra-coset-48-check.py), [astra-stencil-48-check.py](../research/astra-stencil-48-check.py), [static-trial-48-check.py](../research/static-trial-48-check.py) |
| 47 | [astra-measure-47-check.py](../research/astra-measure-47-check.py), [astra-secant-47-check.py](../research/astra-secant-47-check.py), [seed-majorant-47-check.py](../research/seed-majorant-47-check.py) |
| 46 | [astra-face-46-check.py](../research/astra-face-46-check.py), [astra-pick-46-check.py](../research/astra-pick-46-check.py) |
| 45 | [astra-endpoint-45-check.py](../research/astra-endpoint-45-check.py), [astra-strip-45-check.py](../research/astra-strip-45-check.py), [astra-strip-45-loewner.py](../research/astra-strip-45-loewner.py), [astra-strip-45-pick.py](../research/astra-strip-45-pick.py), [endpoint-direction-45-check.py](../research/endpoint-direction-45-check.py) |
| 44 | [astra-critical-44-check.py](../research/astra-critical-44-check.py), [astra-curve-44-check.py](../research/astra-curve-44-check.py), [critical-shell-44-check.py](../research/critical-shell-44-check.py) |
| 43 | [astra-cold-43-check.py](../research/astra-cold-43-check.py), [astra-rooted-43-check.py](../research/astra-rooted-43-check.py), [generator-blocking-43-check.py](../research/generator-blocking-43-check.py) |
| 42 | [astra-witness-resume-42-check.py](../research/astra-witness-resume-42-check.py), [quadratic-mark-42-check.py](../research/quadratic-mark-42-check.py) |
| 41 | [astra-branch-41-check.py](../research/astra-branch-41-check.py), [astra-repair-41-check.py](../research/astra-repair-41-check.py), [twisted-lattice-defect-41-check.py](../research/twisted-lattice-defect-41-check.py) |
| 40 | [astra-completion-40-check.py](../research/astra-completion-40-check.py), [astra-scalar-40-check.py](../research/astra-scalar-40-check.py), [twisted-coset-defect-40-check.py](../research/twisted-coset-defect-40-check.py) |
| 39 | [astra-complex-39-check.py](../research/astra-complex-39-check.py), [astra-positive-39-check.py](../research/astra-positive-39-check.py), [twisted-coset-occupancy-39-check.py](../research/twisted-coset-occupancy-39-check.py) |
| 38 | [astra-prime-repair-38-thresholds.py](../research/astra-prime-repair-38-thresholds.py), [astra-prime-repair-38.py](../research/astra-prime-repair-38.py), [astra-surface-38-check.py](../research/astra-surface-38-check.py) |
| 37 | [astra-cold-37-monodromy.py](../research/astra-cold-37-monodromy.py), [astra-cold-37.py](../research/astra-cold-37.py), [astra-completion-37-check.py](../research/astra-completion-37-check.py), [astra-completion-37.py](../research/astra-completion-37.py), [picard-transfer-37-check.py](../research/picard-transfer-37-check.py) |
| 36 | [astra-averaged-positive-36.py](../research/astra-averaged-positive-36.py), [endpoint-stress-36.py](../research/endpoint-stress-36.py), [marked-pick-jets-36.py](../research/marked-pick-jets-36.py), [parallel-audit-36.py](../research/parallel-audit-36.py), [parallel-cold-complex-36.py](../research/parallel-cold-complex-36.py) |
| 35 | [astra-signed-repair-35.py](../research/astra-signed-repair-35.py), [averaged-mark-35.py](../research/averaged-mark-35.py), [parallel-audit-35.py](../research/parallel-audit-35.py), [parallel-complex-structure-35.py](../research/parallel-complex-structure-35.py) |
| 34 | [astra-conic-primal-34.py](../research/astra-conic-primal-34.py), [complex-branches-34.py](../research/complex-branches-34.py), [parallel-audit-34.py](../research/parallel-audit-34.py), [parallel-schur-response-34-audit.py](../research/parallel-schur-response-34-audit.py), [parallel-schur-response-34-certified.py](../research/parallel-schur-response-34-certified.py), [parallel-schur-response-34.py](../research/parallel-schur-response-34.py) |
| 33 | [astra-hardtail-33-actual.py](../research/astra-hardtail-33-actual.py), [astra-hardtail-33-audit.py](../research/astra-hardtail-33-audit.py), [astra-hardtail-33-certified.py](../research/astra-hardtail-33-certified.py), [astra-hardtail-33-exact.py](../research/astra-hardtail-33-exact.py), [astra-hardtail-33-explore.py](../research/astra-hardtail-33-explore.py), [complex-floor-33.py](../research/complex-floor-33.py), [parallel-audit-33.py](../research/parallel-audit-33.py), [parallel-prime-ui-33-conic.py](../research/parallel-prime-ui-33-conic.py), [parallel-prime-ui-33.py](../research/parallel-prime-ui-33.py) |
| 32 | [astra-prime-phase-32-check.py](../research/astra-prime-phase-32-check.py), [joint-law-32.py](../research/joint-law-32.py), [parallel-audit-32.py](../research/parallel-audit-32.py), [parallel-circulant-source-32.py](../research/parallel-circulant-source-32.py), [schur-mixing-32.py](../research/schur-mixing-32.py) |
| 31 | [astra-nested-moment-31.py](../research/astra-nested-moment-31.py), [nested-lift-31.py](../research/nested-lift-31.py), [nested-phase-31.py](../research/nested-phase-31.py), [parallel-coherent-source-31.py](../research/parallel-coherent-source-31.py) |
| 30 | [astra-arithmetic-coset-30-check.py](../research/astra-arithmetic-coset-30-check.py), [parallel-depth-window-30.py](../research/parallel-depth-window-30.py), [top-tail-transfer-30.py](../research/top-tail-transfer-30.py) |
| 29 | [astra-source-window-29.py](../research/astra-source-window-29.py), [parallel-source-pair-29.py](../research/parallel-source-pair-29.py), [root-coupled-tail-29.py](../research/root-coupled-tail-29.py) |
| 28 | [astra-broad-source-28-check.py](../research/astra-broad-source-28-check.py), [claude-fable-28-check.py](../research/claude-fable-28-check.py), [parallel-integrability-28.py](../research/parallel-integrability-28.py), [parallel-reciprocal-28.py](../research/parallel-reciprocal-28.py), [source-tail-28.py](../research/source-tail-28.py) |
| 27 | [astra-increments-27-check.py](../research/astra-increments-27-check.py), [harmonic-orbit-27.py](../research/harmonic-orbit-27.py), [parallel-rate-27-orbit-audit.py](../research/parallel-rate-27-orbit-audit.py), [parallel-rate-27.py](../research/parallel-rate-27.py), [parallel-transport-27.py](../research/parallel-transport-27.py) |
| 26 | [astra-extraction-26-check.py](../research/astra-extraction-26-check.py), [parallel-activation-26.py](../research/parallel-activation-26.py), [parallel-extrapolation-26.py](../research/parallel-extrapolation-26.py), [reciprocal-seed-26.py](../research/reciprocal-seed-26.py) |
| 25 | [astra-seed-25-check.py](../research/astra-seed-25-check.py), [parallel-cells-25-check.py](../research/parallel-cells-25-check.py), [parallel-random-circulant-25.py](../research/parallel-random-circulant-25.py), [scalar-seed-25.py](../research/scalar-seed-25.py) |
| 24 | [astra-dynamics-24-check.py](../research/astra-dynamics-24-check.py), [parallel-vacancy-24-audit.py](../research/parallel-vacancy-24-audit.py), [parallel-vacancy-24-check.py](../research/parallel-vacancy-24-check.py), [parallel-vacancy-24-square-check.py](../research/parallel-vacancy-24-square-check.py), [pinned-penalty-24.py](../research/pinned-penalty-24.py) |
| 23 | [astra-secant-23-check.py](../research/astra-secant-23-check.py), [mixed-shape-witness-23.py](../research/mixed-shape-witness-23.py), [parallel-directions-23-check.py](../research/parallel-directions-23-check.py), [parallel-graph-shapes-23.py](../research/parallel-graph-shapes-23.py) |
| 22 | [astra-transport-22.py](../research/astra-transport-22.py), [one-sided-quadratic-22.py](../research/one-sided-quadratic-22.py), [parallel-crossratio-22-check.py](../research/parallel-crossratio-22-check.py), [square-pinned-22.py](../research/square-pinned-22.py) |
| 21 | [astra-broad-21-check.py](../research/astra-broad-21-check.py), [parallel-crossratio-21-check.py](../research/parallel-crossratio-21-check.py), [soft-tail-21.py](../research/soft-tail-21.py) |
| 20 | [anchored-repair-20-square.py](../research/anchored-repair-20-square.py), [anchored-repair-20.py](../research/anchored-repair-20.py), [astra-signed-20.py](../research/astra-signed-20.py) |
| 19 | [astra-background-19-certificate.py](../research/astra-background-19-certificate.py), [astra-background-19.py](../research/astra-background-19.py), [threshold-repair-19-certificate.py](../research/threshold-repair-19-certificate.py), [threshold-repair-19.py](../research/threshold-repair-19.py) |
| 18 | [astra-low-layer-18.py](../research/astra-low-layer-18.py), [parallel-ratio-18.py](../research/parallel-ratio-18.py), [parallel-tail-18.py](../research/parallel-tail-18.py), [resolvent-repair-18.py](../research/resolvent-repair-18.py) |
| 17 | [astra-preimage-17.py](../research/astra-preimage-17.py), [parallel-repair-17.py](../research/parallel-repair-17.py) |
| 16 | [astra-source-16.py](../research/astra-source-16.py), [parallel-defect-16.py](../research/parallel-defect-16.py) |
| 15 | [astra-cuts-15.py](../research/astra-cuts-15.py), [parallel-transport-15.py](../research/parallel-transport-15.py) |
| 14 | [astra-sampling-14.py](../research/astra-sampling-14.py), [parallel-complexity-14.py](../research/parallel-complexity-14.py) |
| 13 | [astra-energy-13.py](../research/astra-energy-13.py) |
| 12 | [astra-fourth-12.py](../research/astra-fourth-12.py) |
| 11 | [astra-convolution-11.py](../research/astra-convolution-11.py) |
| Unspecified | [paley-damped-coset-check.py](../research/paley-damped-coset-check.py), [paley-damped-majorant-check.py](../research/paley-damped-majorant-check.py), [paley-damped-window-certificate.py](../research/paley-damped-window-certificate.py), [paley-delayed-absolute-height-observation-check.py](../research/paley-delayed-absolute-height-observation-check.py), [paley-delayed-affine-fiber-energy-check.py](../research/paley-delayed-affine-fiber-energy-check.py), [paley-delayed-block-contact-check.py](../research/paley-delayed-block-contact-check.py), [paley-delayed-capped-credit-projection-check.py](../research/paley-delayed-capped-credit-projection-check.py), [paley-delayed-centered-compression-filter-check.py](../research/paley-delayed-centered-compression-filter-check.py), [paley-delayed-clipped-affine-groups-check.py](../research/paley-delayed-clipped-affine-groups-check.py), [paley-delayed-common-sign-supports-check.py](../research/paley-delayed-common-sign-supports-check.py), [paley-delayed-common-support-gap-certificate.py](../research/paley-delayed-common-support-gap-certificate.py), [paley-delayed-complement-observation-check.py](../research/paley-delayed-complement-observation-check.py), [paley-delayed-covariance-products-check.py](../research/paley-delayed-covariance-products-check.py), [paley-delayed-credited-velocity-check.py](../research/paley-delayed-credited-velocity-check.py), [paley-delayed-cross-scale-activation-check.py](../research/paley-delayed-cross-scale-activation-check.py), [paley-delayed-curvature-credit-check.py](../research/paley-delayed-curvature-credit-check.py), [paley-delayed-directional-lag-check.py](../research/paley-delayed-directional-lag-check.py), [paley-delayed-endpoint-change-check.py](../research/paley-delayed-endpoint-change-check.py), [paley-delayed-filtered-prefix-check.py](../research/paley-delayed-filtered-prefix-check.py), [paley-delayed-four-shift-dilation-check.py](../research/paley-delayed-four-shift-dilation-check.py), [paley-delayed-frozen-root-check.py](../research/paley-delayed-frozen-root-check.py), [paley-delayed-full-credit-sign-check.py](../research/paley-delayed-full-credit-sign-check.py), [paley-delayed-instantaneous-gap-certificate.py](../research/paley-delayed-instantaneous-gap-certificate.py), [paley-delayed-intermediate-root-check.py](../research/paley-delayed-intermediate-root-check.py), [paley-delayed-low-height-transfer-check.py](../research/paley-delayed-low-height-transfer-check.py), [paley-delayed-masked-budget-check.py](../research/paley-delayed-masked-budget-check.py), [paley-delayed-mixed-difference-check.py](../research/paley-delayed-mixed-difference-check.py), [paley-delayed-mixed-spikes-check.py](../research/paley-delayed-mixed-spikes-check.py), [paley-delayed-negative-parity-check.py](../research/paley-delayed-negative-parity-check.py), [paley-delayed-negative-square-pairing-check.py](../research/paley-delayed-negative-square-pairing-check.py), [paley-delayed-output-interior-occupation-check.py](../research/paley-delayed-output-interior-occupation-check.py), [paley-delayed-paired-root-check.py](../research/paley-delayed-paired-root-check.py), [paley-delayed-passage-blocks-check.py](../research/paley-delayed-passage-blocks-check.py), [paley-delayed-passage-current-negative-probe-check.py](../research/paley-delayed-passage-current-negative-probe-check.py), [paley-delayed-passage-displacement-check.py](../research/paley-delayed-passage-displacement-check.py), [paley-delayed-passage-exterior-balance-check.py](../research/paley-delayed-passage-exterior-balance-check.py), [paley-delayed-passage-fixed-exterior-split-check.py](../research/paley-delayed-passage-fixed-exterior-split-check.py), [paley-delayed-passage-gram-check.py](../research/paley-delayed-passage-gram-check.py), [paley-delayed-passage-large-coefficients-check.py](../research/paley-delayed-passage-large-coefficients-check.py), [paley-delayed-passage-localized-debit-check.py](../research/paley-delayed-passage-localized-debit-check.py), [paley-delayed-passage-nearby-negative-cut-check.py](../research/paley-delayed-passage-nearby-negative-cut-check.py), [paley-delayed-passage-positive-sector-height-cap-check.py](../research/paley-delayed-passage-positive-sector-height-cap-check.py), [paley-delayed-passage-receiver-averages-check.py](../research/paley-delayed-passage-receiver-averages-check.py), [paley-delayed-passage-receiver-common-sector-mask-check.py](../research/paley-delayed-passage-receiver-common-sector-mask-check.py), [paley-delayed-passage-receiver-cubic-twists-check.py](../research/paley-delayed-passage-receiver-cubic-twists-check.py), [paley-delayed-passage-receiver-double-distinct-sixth-check.py](../research/paley-delayed-passage-receiver-double-distinct-sixth-check.py), [paley-delayed-passage-receiver-dyadic-endpoints-check.py](../research/paley-delayed-passage-receiver-dyadic-endpoints-check.py), [paley-delayed-passage-receiver-flat-fourth-check.py](../research/paley-delayed-passage-receiver-flat-fourth-check.py), [paley-delayed-passage-receiver-growth-check.py](../research/paley-delayed-passage-receiver-growth-check.py), [paley-delayed-passage-receiver-lag-covariance-check.py](../research/paley-delayed-passage-receiver-lag-covariance-check.py), [paley-delayed-passage-receiver-mask-translations-check.py](../research/paley-delayed-passage-receiver-mask-translations-check.py), [paley-delayed-passage-receiver-nearby-time-modes-check.py](../research/paley-delayed-passage-receiver-nearby-time-modes-check.py), [paley-delayed-passage-receiver-negative-resolvent-check.py](../research/paley-delayed-passage-receiver-negative-resolvent-check.py), [paley-delayed-passage-receiver-packet-gram-check.py](../research/paley-delayed-passage-receiver-packet-gram-check.py), [paley-delayed-passage-receiver-paired-persistence-check.py](../research/paley-delayed-passage-receiver-paired-persistence-check.py), [paley-delayed-passage-receiver-paired-probes-check.py](../research/paley-delayed-passage-receiver-paired-probes-check.py), [paley-delayed-passage-receiver-resonance-relations-check.py](../research/paley-delayed-passage-receiver-resonance-relations-check.py), [paley-delayed-passage-receiver-short-block-resolvent-check.py](../research/paley-delayed-passage-receiver-short-block-resolvent-check.py), [paley-delayed-passage-receiver-six-shift-cubic-check.py](../research/paley-delayed-passage-receiver-six-shift-cubic-check.py), [paley-delayed-passage-receiver-source-correlations-check.py](../research/paley-delayed-passage-receiver-source-correlations-check.py), [paley-delayed-passage-receiver-spatial-band-check.py](../research/paley-delayed-passage-receiver-spatial-band-check.py), [paley-delayed-passage-receiver-static-diagonals-check.py](../research/paley-delayed-passage-receiver-static-diagonals-check.py), [paley-delayed-passage-receiver-synchronized-loss-check.py](../research/paley-delayed-passage-receiver-synchronized-loss-check.py), [paley-delayed-passage-receiver-time-band-check.py](../research/paley-delayed-passage-receiver-time-band-check.py), [paley-delayed-passage-receiver-unaveraged-cubic-check.py](../research/paley-delayed-passage-receiver-unaveraged-cubic-check.py), [paley-delayed-passage-static-cross-sector-check.py](../research/paley-delayed-passage-static-cross-sector-check.py), [paley-delayed-passage-static-endpoints-check.py](../research/paley-delayed-passage-static-endpoints-check.py), [paley-delayed-passage-static-relations-check.py](../research/paley-delayed-passage-static-relations-check.py), [paley-delayed-passage-static-velocity-obstruction-check.py](../research/paley-delayed-passage-static-velocity-obstruction-check.py), [paley-delayed-passage-temporal-band-check.py](../research/paley-delayed-passage-temporal-band-check.py), [paley-delayed-passage-two-row-contrast-check.py](../research/paley-delayed-passage-two-row-contrast-check.py), [paley-delayed-passage-velocity-gram-cutoff-check.py](../research/paley-delayed-passage-velocity-gram-cutoff-check.py), [paley-delayed-passage-zero-floor-sampling-check.py](../research/paley-delayed-passage-zero-floor-sampling-check.py), [paley-delayed-persistent-affine-output-check.py](../research/paley-delayed-persistent-affine-output-check.py), [paley-delayed-persistent-endpoint-split-check.py](../research/paley-delayed-persistent-endpoint-split-check.py), [paley-delayed-pooled-complement-check.py](../research/paley-delayed-pooled-complement-check.py), [paley-delayed-prefix-record-check.py](../research/paley-delayed-prefix-record-check.py), [paley-delayed-receiver-fourth-moment-check.py](../research/paley-delayed-receiver-fourth-moment-check.py), [paley-delayed-root-band-check.py](../research/paley-delayed-root-band-check.py), [paley-delayed-root-response-check.py](../research/paley-delayed-root-response-check.py), [paley-delayed-schur-credit-tail-check.py](../research/paley-delayed-schur-credit-tail-check.py), [paley-delayed-schur-moments-and-source-check.py](../research/paley-delayed-schur-moments-and-source-check.py), [paley-delayed-schur-simple-paths-check.py](../research/paley-delayed-schur-simple-paths-check.py), [paley-delayed-sector-saturation-check.py](../research/paley-delayed-sector-saturation-check.py), [paley-delayed-shifted-covariance-check.py](../research/paley-delayed-shifted-covariance-check.py), [paley-delayed-signed-window-differences-check.py](../research/paley-delayed-signed-window-differences-check.py), [paley-delayed-stationary-credit-difference-check.py](../research/paley-delayed-stationary-credit-difference-check.py), [paley-delayed-stationary-phase-credit-check.py](../research/paley-delayed-stationary-phase-credit-check.py), [paley-delayed-stationary-root-check.py](../research/paley-delayed-stationary-root-check.py), [paley-delayed-temporal-modes-check.py](../research/paley-delayed-temporal-modes-check.py), [paley-delayed-terminal-flat-fourth-check.py](../research/paley-delayed-terminal-flat-fourth-check.py), [paley-delayed-terminal-fourth-ratios-check.py](../research/paley-delayed-terminal-fourth-ratios-check.py), [paley-delayed-terminal-ratio-credit-pairing-check.py](../research/paley-delayed-terminal-ratio-credit-pairing-check.py), [paley-delayed-terminal-ratio-mark-check.py](../research/paley-delayed-terminal-ratio-mark-check.py), [paley-delayed-threshold-covariance-check.py](../research/paley-delayed-threshold-covariance-check.py), [paley-delayed-velocity-frequency-check.py](../research/paley-delayed-velocity-frequency-check.py), [paley-delayed-zero-floor-curvature-check.py](../research/paley-delayed-zero-floor-curvature-check.py), [paley-signed-defect-bad-square-growth-check.py](../research/paley-signed-defect-bad-square-growth-check.py), [paley-signed-defect-complement-shifts-check.py](../research/paley-signed-defect-complement-shifts-check.py), [paley-signed-defect-contact-resolvent-check.py](../research/paley-signed-defect-contact-resolvent-check.py), [paley-signed-defect-contact-transport-check.py](../research/paley-signed-defect-contact-transport-check.py), [paley-signed-defect-coset-mark-check.py](../research/paley-signed-defect-coset-mark-check.py), [paley-signed-defect-coset-offset-check.py](../research/paley-signed-defect-coset-offset-check.py), [paley-signed-defect-critical-coset-rounding-check.py](../research/paley-signed-defect-critical-coset-rounding-check.py), [paley-signed-defect-endpoint-gram-check.py](../research/paley-signed-defect-endpoint-gram-check.py), [paley-signed-defect-endpoint-prefix-certificate.py](../research/paley-signed-defect-endpoint-prefix-certificate.py), [paley-signed-defect-exterior-negative-check.py](../research/paley-signed-defect-exterior-negative-check.py), [paley-signed-defect-exterior-spread-check.py](../research/paley-signed-defect-exterior-spread-check.py), [paley-signed-defect-fejer-returns-check.py](../research/paley-signed-defect-fejer-returns-check.py), [paley-signed-defect-frequency-references-check.py](../research/paley-signed-defect-frequency-references-check.py), [paley-signed-defect-high-mode-ratios-check.py](../research/paley-signed-defect-high-mode-ratios-check.py), [paley-signed-defect-internal-external-check.py](../research/paley-signed-defect-internal-external-check.py), [paley-signed-defect-joint-mask-check.py](../research/paley-signed-defect-joint-mask-check.py), [paley-signed-defect-mixed-convolution-check.py](../research/paley-signed-defect-mixed-convolution-check.py), [paley-signed-defect-orbit-thinning-check.py](../research/paley-signed-defect-orbit-thinning-check.py), [paley-signed-defect-overlap-height-check.py](../research/paley-signed-defect-overlap-height-check.py), [paley-signed-defect-physical-overlap-check.py](../research/paley-signed-defect-physical-overlap-check.py), [paley-signed-defect-product-relations-check.py](../research/paley-signed-defect-product-relations-check.py), [paley-signed-defect-profile.py](../research/paley-signed-defect-profile.py), [paley-signed-defect-support-exit-certificate.py](../research/paley-signed-defect-support-exit-certificate.py), [paley-signed-defect-switch-law-check.py](../research/paley-signed-defect-switch-law-check.py), [paley-signed-defect-two-offset-mixed-check.py](../research/paley-signed-defect-two-offset-mixed-check.py), [paley-signed-defect-unmarked-returns-check.py](../research/paley-signed-defect-unmarked-returns-check.py), [paley-signed-defect-weighted-sampling-check.py](../research/paley-signed-defect-weighted-sampling-check.py), [paley-uncapping-cap-loss.py](../research/paley-uncapping-cap-loss.py), [weighted-adjusted-cap-sweep.py](../research/weighted-adjusted-cap-sweep.py) |

## Updating the catalogue

The machine-readable source is [scripts/python-tools.json](../scripts/python-tools.json). It records source hashes and static imports within the published Python files. Static imports omit dynamic loads and data dependencies.

After the intended research code is published, refresh from its published Git reference:

```sh
git fetch origin
python3 scripts/paley.py index --ref origin/main --write
python3 scripts/paley.py index --check
```

`index --check` compares the catalogue and this guide with their recorded source revision. It does not infer a newer published version or certify a mathematical result. Supplying `--ref` explicitly compares with that revision instead. No source program or acceptance record is rewritten.
