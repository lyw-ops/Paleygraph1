# Research index

Generated from the acceptance records present in this working tree. This index is navigation; the linked records retain their own scope, review history and limitations.

Refresh with `python3 scripts/research_index.py --write` from the repository root; check freshness with `python3 scripts/research_index.py --check`. Run the script without options for a live summary.

## Latest recorded acceptance

- Round: **348** — [round-348-acceptance.json](round-348-acceptance.json).
- Target status reported by this record: `Open. (G), limsup theta_+(p)/sqrt p < 1 at primes p = 1 mod 4, Conjecture 26, U(c) (row B3), EH at fixed width and the lemma (35) of R347, JR on the Fourier-peaked class, S1 and both halves of C24 are open and unchanged. R348 was a proof attempt, prove or stop, on a polynomial-rate, prime-specific uncertainty bound: PG-A (lambda_min(A_t) >= p^(-K) at t = p^(-1/5) for the Gram matrix of R347 Lemma 6) and PG-T (1 - lambda_max(T_{D_+}) >= p^(-K)). Neither is proved or refuted. The round put on record partial results that are field-general or hold at squares, an exponentially small explicit rate for the compression gap, and a structural analysis of the square case; none is a prime-specific input at density scale and no recorded obligation is smaller.`.
- Acceptance timestamp in the record: `2026-12-12T09:30:24.000910+00:00`.
- Read the [latest ledger entries](ledger.md) alongside the record and its route notes.
- Files from later rounds may be in progress; their presence alone gives them no acceptance status.
- The working tree can contain unpublished records. Use Git status to distinguish local work from a committed snapshot.

### Route notes named in this record

- [claude-a2-spectral-edge-325.md](claude-a2-spectral-edge-325.md)
- [claude-independent-audit-route-selection-347.md](claude-independent-audit-route-selection-347.md)
- [claude-route-status-audit-332.md](claude-route-status-audit-332.md)
- [claude-scale-barrier-343.md](claude-scale-barrier-343.md)
- [fourier.md](fourier.md)
- [gpt-hoffman-strictness-200.md](gpt-hoffman-strictness-200.md)
- [gpt-independent-audit-polynomial-gap-348.md](gpt-independent-audit-polynomial-gap-348.md)
- [gpt-polynomial-gap-348.md](gpt-polynomial-gap-348.md)
- [gpt-route-selection-347.md](gpt-route-selection-347.md)
- [square-order-control.md](square-order-control.md)

### Priorities recorded by the research session

1. Record the four assessed routes as unchanged: U(c) (r342-uc-small-support), S1 at the core size with the structured half of C24 (r345-s1-core-size), JR (r345-jacobi-rectangles) and EH (r347-exact-hole-extension). No recorded remaining obligation is smaller; Corollary 3 is not a new obstruction for EH because no live route used the barred extraction. No removed or weakened assessment: rounds without progress become 2 of 3 (347 to 348).
2. Stop rule of the round (prove or stop): stop. Round 349 of the user's grant is not used: R348 produced no proof of PG-A and, by the audit and the coordinator's reading, no usable new input. The coordinator reports to the user, who decides.
3. Results worth keeping in the mathematical record with their scopes: the second-moment asymptotic (Theorem 1), the scoped determinant-extraction barrier, the explicit compression rates (33) and (37), Theorem 5 with the audit's range, and, as the most substantial new mathematics, the square-order packet analysis (Lemmas 8-9, Theorems 10-12): strictness of the compression to D_+ at every sufficiently large square order and r Delta_q <= 3/4 + o(1).
4. Route judgment of the audit, shared by the closing session: no route on record can make progress toward (G) with the inputs on record; the missing input is quantitative control of a prescribed arithmetic sampling problem beyond square-root scale that detects a single approximate kernel direction (compatible with the exact square counterexample), or comparably strong prime-specific cancellation for the genuine signed sources. Caveat on the review: the auditor is the worker's own model and had no repository access; the closing session followed the main proofs by hand and replayed the numerics, but Lemma 8 was checked line by line by the auditor only.

## Acceptance record archive

Rows are ordered by round, not by filename. A record may cover one route or an entire round; multiple records in one round are listed separately. Earlier work without a separate acceptance record is introduced in the [background guide](../docs/RESEARCH.md) and the ledger.

| Round | Acceptance record |
| --- | --- |
| 348 | [round-348-acceptance.json](round-348-acceptance.json) |
| 347 | [round-347-acceptance.json](round-347-acceptance.json) |
| 346 | [round-346-acceptance.json](round-346-acceptance.json) |
| 345 | [round-345-acceptance.json](round-345-acceptance.json) |
| 344 | [round-344-acceptance.json](round-344-acceptance.json) |
| 343 | [round-343-acceptance.json](round-343-acceptance.json) |
| 342 | [round-342-acceptance.json](round-342-acceptance.json) |
| 341 | [round-341-acceptance.json](round-341-acceptance.json) |
| 340 | [round-340-acceptance.json](round-340-acceptance.json) |
| 339 | [round-339-acceptance.json](round-339-acceptance.json) |
| 338 | [round-338-acceptance.json](round-338-acceptance.json) |
| 337 | [round-337-acceptance.json](round-337-acceptance.json) |
| 336 | [round-336-acceptance.json](round-336-acceptance.json) |
| 335 | [round-335-acceptance.json](round-335-acceptance.json) |
| 334 | [round-334-acceptance.json](round-334-acceptance.json) |
| 333 | [round-333-acceptance.json](round-333-acceptance.json) |
| 332 | [round-332-acceptance.json](round-332-acceptance.json) |
| 331 | [round-331-acceptance.json](round-331-acceptance.json) |
| 330 | [round-330-acceptance.json](round-330-acceptance.json) |
| 329 | [round-329-acceptance.json](round-329-acceptance.json) |
| 328 | [round-328-acceptance.json](round-328-acceptance.json) |
| 327 | [round-327-acceptance.json](round-327-acceptance.json) |
| 326 | [round-326-acceptance.json](round-326-acceptance.json) |
| 325 | [round-325-acceptance.json](round-325-acceptance.json) |
| 324 | [round-324-acceptance.json](round-324-acceptance.json) |
| 323 | [round-323-acceptance.json](round-323-acceptance.json) |
| 322 | [round-322-acceptance.json](round-322-acceptance.json) |
| 321 | [round-321-acceptance.json](round-321-acceptance.json) |
| 320 | [round-320-acceptance.json](round-320-acceptance.json) |
| 319 | [round-319-acceptance.json](round-319-acceptance.json) |
| 318 | [round-318-acceptance.json](round-318-acceptance.json) |
| 317 | [round-317-acceptance.json](round-317-acceptance.json) |
| 316 | [round-316-acceptance.json](round-316-acceptance.json) |
| 315 | [round-315-acceptance.json](round-315-acceptance.json) |
| 314 | [round-314-acceptance.json](round-314-acceptance.json) |
| 313 | [round-313-acceptance.json](round-313-acceptance.json) |
| 312 | [round-312-acceptance.json](round-312-acceptance.json) |
| 311 | [round-311-acceptance.json](round-311-acceptance.json) |
| 310 | [round-310-acceptance.json](round-310-acceptance.json) |
| 309 | [round-309-acceptance.json](round-309-acceptance.json) |
| 308 | [round-308-acceptance.json](round-308-acceptance.json) |
| 307 | [round-307-acceptance.json](round-307-acceptance.json) |
| 306 | [round-306-acceptance.json](round-306-acceptance.json) |
| 305 | [round-305-acceptance.json](round-305-acceptance.json) |
| 304 | [round-304-acceptance.json](round-304-acceptance.json) |
| 303 | [round-303-acceptance.json](round-303-acceptance.json) |
| 302 | [round-302-acceptance.json](round-302-acceptance.json) |
| 301 | [round-301-acceptance.json](round-301-acceptance.json) |
| 300 | [round-300-acceptance.json](round-300-acceptance.json) |
| 299 | [round-299-acceptance.json](round-299-acceptance.json) |
| 298 | [round-298-acceptance.json](round-298-acceptance.json) |
| 297 | [round-297-acceptance.json](round-297-acceptance.json) |
| 296 | [round-296-acceptance.json](round-296-acceptance.json) |
| 295 | [round-295-acceptance.json](round-295-acceptance.json) |
| 294 | [round-294-acceptance.json](round-294-acceptance.json) |
| 293 | [round-293-acceptance.json](round-293-acceptance.json) |
| 292 | [round-292-acceptance.json](round-292-acceptance.json) |
| 291 | [round-291-acceptance.json](round-291-acceptance.json) |
| 290 | [round-290-acceptance.json](round-290-acceptance.json) |
| 289 | [round-289-acceptance.json](round-289-acceptance.json) |
| 288 | [round-288-acceptance.json](round-288-acceptance.json) |
| 287 | [round-287-acceptance.json](round-287-acceptance.json) |
| 286 | [round-286-acceptance.json](round-286-acceptance.json) |
| 285 | [round-285-acceptance.json](round-285-acceptance.json) |
| 284 | [round-284-acceptance.json](round-284-acceptance.json) |
| 283 | [round-283-acceptance.json](round-283-acceptance.json) |
| 282 | [round-282-acceptance.json](round-282-acceptance.json) |
| 281 | [round-281-acceptance.json](round-281-acceptance.json) |
| 280 | [round-280-acceptance.json](round-280-acceptance.json) |
| 279 | [round-279-acceptance.json](round-279-acceptance.json) |
| 278 | [round-278-acceptance.json](round-278-acceptance.json) |
| 277 | [round-277-acceptance.json](round-277-acceptance.json) |
| 276 | [round-276-acceptance.json](round-276-acceptance.json) |
| 275 | [round-275-acceptance.json](round-275-acceptance.json) |
| 274 | [round-274-acceptance.json](round-274-acceptance.json) |
| 273 | [round-273-acceptance.json](round-273-acceptance.json) |
| 272 | [round-272-acceptance.json](round-272-acceptance.json) |
| 271 | [round-271-acceptance.json](round-271-acceptance.json) |
| 270 | [round-270-acceptance.json](round-270-acceptance.json) |
| 269 | [round-269-acceptance.json](round-269-acceptance.json) |
| 268 | [round-268-acceptance.json](round-268-acceptance.json) |
| 267 | [round-267-acceptance.json](round-267-acceptance.json) |
| 266 | [round-266-acceptance.json](round-266-acceptance.json) |
| 265 | [round-265-acceptance.json](round-265-acceptance.json) |
| 264 | [round-264-acceptance.json](round-264-acceptance.json) |
| 263 | [round-263-acceptance.json](round-263-acceptance.json) |
| 262 | [round-262-acceptance.json](round-262-acceptance.json) |
| 261 | [round-261-acceptance.json](round-261-acceptance.json) |
| 260 | [round-260-acceptance.json](round-260-acceptance.json) |
| 259 | [round-259-acceptance.json](round-259-acceptance.json) |
| 258 | [round-258-acceptance.json](round-258-acceptance.json) |
| 257 | [round-257-acceptance.json](round-257-acceptance.json) |
| 256 | [round-256-acceptance.json](round-256-acceptance.json) |
| 255 | [round-255-acceptance.json](round-255-acceptance.json) |
| 254 | [round-254-acceptance.json](round-254-acceptance.json) |
| 253 | [round-253-acceptance.json](round-253-acceptance.json) |
| 252 | [round-252-acceptance.json](round-252-acceptance.json) |
| 251 | [round-251-acceptance.json](round-251-acceptance.json) |
| 250 | [round-250-acceptance.json](round-250-acceptance.json) |
| 249 | [round-249-acceptance.json](round-249-acceptance.json) |
| 248 | [round-248-acceptance.json](round-248-acceptance.json) |
| 247 | [round-247-acceptance.json](round-247-acceptance.json) |
| 246 | [round-246-acceptance.json](round-246-acceptance.json) |
| 245 | [round-245-acceptance.json](round-245-acceptance.json) |
| 244 | [round-244-acceptance.json](round-244-acceptance.json) |
| 243 | [round-243-acceptance.json](round-243-acceptance.json) |
| 242 | [round-242-acceptance.json](round-242-acceptance.json) |
| 241 | [round-241-acceptance.json](round-241-acceptance.json) |
| 240 | [round-240-acceptance.json](round-240-acceptance.json) |
| 239 | [round-239-acceptance.json](round-239-acceptance.json) |
| 238 | [round-238-acceptance.json](round-238-acceptance.json) |
| 237 | [round-237-acceptance.json](round-237-acceptance.json) |
| 236 | [round-236-acceptance.json](round-236-acceptance.json) |
| 235 | [round-235-acceptance.json](round-235-acceptance.json) |
| 234 | [round-234-acceptance.json](round-234-acceptance.json) |
| 233 | [round-233-acceptance.json](round-233-acceptance.json) |
| 232 | [round-232-acceptance.json](round-232-acceptance.json) |
| 231 | [round-231-acceptance.json](round-231-acceptance.json) |
| 230 | [round-230-acceptance.json](round-230-acceptance.json) |
| 229 | [round-229-acceptance.json](round-229-acceptance.json) |
| 228 | [round-228-acceptance.json](round-228-acceptance.json) |
| 227 | [round-227-acceptance.json](round-227-acceptance.json) |
| 226 | [round-226-acceptance.json](round-226-acceptance.json) |
| 225 | [round-225-acceptance.json](round-225-acceptance.json) |
| 224 | [round-224-acceptance.json](round-224-acceptance.json) |
| 223 | [round-223-acceptance.json](round-223-acceptance.json) |
| 222 | [round-222-acceptance.json](round-222-acceptance.json) |
| 221 | [round-221-acceptance.json](round-221-acceptance.json) |
| 220 | [round-220-acceptance.json](round-220-acceptance.json) |
| 219 | [round-219-acceptance.json](round-219-acceptance.json) |
| 218 | [round-218-acceptance.json](round-218-acceptance.json) |
| 217 | [round-217-acceptance.json](round-217-acceptance.json) |
| 216 | [round-216-acceptance.json](round-216-acceptance.json) |
| 215 | [round-215-acceptance.json](round-215-acceptance.json) |
| 214 | [round-214-acceptance.json](round-214-acceptance.json) |
| 213 | [round-213-acceptance.json](round-213-acceptance.json) |
| 212 | [round-212-acceptance.json](round-212-acceptance.json) |
| 211 | [round-211-acceptance.json](round-211-acceptance.json) |
| 210 | [round-210-acceptance.json](round-210-acceptance.json) |
| 209 | [round-209-acceptance.json](round-209-acceptance.json) |
| 208 | [round-208-acceptance.json](round-208-acceptance.json) |
| 207 | [round-207-acceptance.json](round-207-acceptance.json) |
| 206 | [round-206-acceptance.json](round-206-acceptance.json) |
| 205 | [round-205-acceptance.json](round-205-acceptance.json) |
| 204 | [round-204-acceptance.json](round-204-acceptance.json) |
| 203 | [round-203-acceptance.json](round-203-acceptance.json) |
| 202 | [round-202-acceptance.json](round-202-acceptance.json) |
| 201 | [round-201-acceptance.json](round-201-acceptance.json) |
| 200 | [round-200-acceptance.json](round-200-acceptance.json) |
| 199 | [round-199-acceptance.json](round-199-acceptance.json) |
| 198 | [round-198-acceptance.json](round-198-acceptance.json) |
| 197 | [round-197-acceptance.json](round-197-acceptance.json) |
| 196 | [round-196-acceptance.json](round-196-acceptance.json) |
| 195 | [round-195-acceptance.json](round-195-acceptance.json) |
| 194 | [round-194-acceptance.json](round-194-acceptance.json) |
| 193 | [round-193-acceptance.json](round-193-acceptance.json) |
| 192 | [round-192-acceptance.json](round-192-acceptance.json) |
| 191 | [round-191-acceptance.json](round-191-acceptance.json) |
| 190 | [round-190-acceptance.json](round-190-acceptance.json) |
| 189 | [round-189-acceptance.json](round-189-acceptance.json) |
| 188 | [round-188-acceptance.json](round-188-acceptance.json) |
| 187 | [round-187-acceptance.json](round-187-acceptance.json) |
| 186 | [round-186-acceptance.json](round-186-acceptance.json) |
| 185 | [round-185-acceptance.json](round-185-acceptance.json) |
| 184 | [round-184-acceptance.json](round-184-acceptance.json) |
| 183 | [round-183-acceptance.json](round-183-acceptance.json) |
| 182 | [round-182-acceptance.json](round-182-acceptance.json) |
| 181 | [round-181-acceptance.json](round-181-acceptance.json) |
| 180 | [round-180-acceptance.json](round-180-acceptance.json) |
| 179 | [round-179-acceptance.json](round-179-acceptance.json) |
| 178 | [round-178-acceptance.json](round-178-acceptance.json) |
| 177 | [round-177-acceptance.json](round-177-acceptance.json) |
| 176 | [round-176-acceptance.json](round-176-acceptance.json) |
| 175 | [round-175-acceptance.json](round-175-acceptance.json) |
| 174 | [round-174-acceptance.json](round-174-acceptance.json) |
| 173 | [round-173-acceptance.json](round-173-acceptance.json) |
| 172 | [round-172-acceptance.json](round-172-acceptance.json) |
| 171 | [round-171-acceptance.json](round-171-acceptance.json) |
| 170 | [round-170-acceptance.json](round-170-acceptance.json) |
| 169 | [round-169-acceptance.json](round-169-acceptance.json) |
| 168 | [round-168-acceptance.json](round-168-acceptance.json) |
| 167 | [round-167-acceptance.json](round-167-acceptance.json) |
| 166 | [round-166-acceptance.json](round-166-acceptance.json) |
| 165 | [round-165-acceptance.json](round-165-acceptance.json) |
| 164 | [round-164-acceptance.json](round-164-acceptance.json) |
| 163 | [round-163-acceptance.json](round-163-acceptance.json) |
| 162 | [round-162-acceptance.json](round-162-acceptance.json) |
| 161 | [round-161-acceptance.json](round-161-acceptance.json) |
| 160 | [round-160-acceptance.json](round-160-acceptance.json) |
| 159 | [round-159-acceptance.json](round-159-acceptance.json) |
| 158 | [round-158-acceptance.json](round-158-acceptance.json) |
| 157 | [round-157-acceptance.json](round-157-acceptance.json) |
| 156 | [round-156-acceptance.json](round-156-acceptance.json) |
| 155 | [round-155-acceptance.json](round-155-acceptance.json) |
| 154 | [round-154-acceptance.json](round-154-acceptance.json) |
| 153 | [round-153-acceptance.json](round-153-acceptance.json) |
| 152 | [round-152-acceptance.json](round-152-acceptance.json) |
| 151 | [round-151-acceptance.json](round-151-acceptance.json) |
| 150 | [round-150-acceptance.json](round-150-acceptance.json) |
| 149 | [round-149-acceptance.json](round-149-acceptance.json) |
| 148 | [round-148-acceptance.json](round-148-acceptance.json) |
| 147 | [round-147-acceptance.json](round-147-acceptance.json) |
| 146 | [round-146-acceptance.json](round-146-acceptance.json) |
| 145 | [round-145-acceptance.json](round-145-acceptance.json) |
| 144 | [round-144-acceptance.json](round-144-acceptance.json) |
| 143 | [round-143-acceptance.json](round-143-acceptance.json) |
| 142 | [round-142-acceptance.json](round-142-acceptance.json) |
| 141 | [round-141-acceptance.json](round-141-acceptance.json) |
| 140 | [round-140-acceptance.json](round-140-acceptance.json) |
| 139 | [round-139-acceptance.json](round-139-acceptance.json) |
| 138 | [round-138-acceptance.json](round-138-acceptance.json) |
| 137 | [round-137-acceptance.json](round-137-acceptance.json) |
| 136 | [round-136-acceptance.json](round-136-acceptance.json) |
| 135 | [round-135-acceptance.json](round-135-acceptance.json) |
| 134 | [round-134-acceptance.json](round-134-acceptance.json) |
| 133 | [round-133-acceptance.json](round-133-acceptance.json) |
| 132 | [round-132-acceptance.json](round-132-acceptance.json) |
| 131 | [round-131-acceptance.json](round-131-acceptance.json) |
| 130 | [round-130-acceptance.json](round-130-acceptance.json) |
| 129 | [round-129-acceptance.json](round-129-acceptance.json) |
| 128 | [round-128-acceptance.json](round-128-acceptance.json) |
| 127 | [round-127-acceptance.json](round-127-acceptance.json) |
| 126 | [round-126-acceptance.json](round-126-acceptance.json) |
| 125 | [round-125-acceptance.json](round-125-acceptance.json) |
| 124 | [round-124-acceptance.json](round-124-acceptance.json) |
| 123 | [round-123-acceptance.json](round-123-acceptance.json) |
| 122 | [round-122-acceptance.json](round-122-acceptance.json) |
| 121 | [round-121-acceptance.json](round-121-acceptance.json) |
| 120 | [round-120-acceptance.json](round-120-acceptance.json) |
| 119 | [round-119-acceptance.json](round-119-acceptance.json) |
| 118 | [round-118-acceptance.json](round-118-acceptance.json) |
| 117 | [round-117-acceptance.json](round-117-acceptance.json) |
| 116 | [round-116-acceptance.json](round-116-acceptance.json) |
| 115 | [round-115-acceptance.json](round-115-acceptance.json) |
| 114 | [round-114-acceptance.json](round-114-acceptance.json) |
| 113 | [round-113-acceptance.json](round-113-acceptance.json) |
| 112 | [round-112-acceptance.json](round-112-acceptance.json) |
| 111 | [round-111-acceptance.json](round-111-acceptance.json) |
| 110 | [round-110-acceptance.json](round-110-acceptance.json) |
| 109 | [round-109-acceptance.json](round-109-acceptance.json) |
| 108 | [round-108-acceptance.json](round-108-acceptance.json) |
| 107 | [round-107-acceptance.json](round-107-acceptance.json) |
| 106 | [round-106-acceptance.json](round-106-acceptance.json) |
| 105 | [round-105-acceptance.json](round-105-acceptance.json) |
| 104 | [round-104-acceptance.json](round-104-acceptance.json) |
| 103 | [round-103-acceptance.json](round-103-acceptance.json) |
| 102 | [round-102-acceptance.json](round-102-acceptance.json) |
| 101 | [round-101-acceptance.json](round-101-acceptance.json) |
| 100 | [round-100-acceptance.json](round-100-acceptance.json) |
| 99 | [round-99-acceptance.json](round-99-acceptance.json) |
| 98 | [round-98-acceptance.json](round-98-acceptance.json) |
| 97 | [round-97-acceptance.json](round-97-acceptance.json) |
| 96 | [round-96-acceptance.json](round-96-acceptance.json) |
| 95 | [round-95-acceptance.json](round-95-acceptance.json) |
| 94 | [round-94-acceptance.json](round-94-acceptance.json) |
| 93 | [round-93-acceptance.json](round-93-acceptance.json) |
| 92 | [round-92-acceptance.json](round-92-acceptance.json) |
| 91 | [round-91-acceptance.json](round-91-acceptance.json) |
| 90 | [round-90-acceptance.json](round-90-acceptance.json) |
| 89 | [round-89-acceptance.json](round-89-acceptance.json) |
| 88 | [round-88-acceptance.json](round-88-acceptance.json) |
| 87 | [round-87-acceptance.json](round-87-acceptance.json) |
| 86 | [round-86-acceptance.json](round-86-acceptance.json) |
| 85 | [round-85-acceptance.json](round-85-acceptance.json) |
| 84 | [round-84-acceptance.json](round-84-acceptance.json) |
| 83 | [round-83-acceptance.json](round-83-acceptance.json) |
| 82 | [round-82-acceptance.json](round-82-acceptance.json) |
| 81 | [round-81-acceptance.json](round-81-acceptance.json) |
| 80 | [round-80-acceptance.json](round-80-acceptance.json) |
| 79 | [round-79-acceptance.json](round-79-acceptance.json) |
| 78 | [round-78-acceptance.json](round-78-acceptance.json) |
| 77 | [round-77-acceptance.json](round-77-acceptance.json) |
| 76 | [round-76-acceptance.json](round-76-acceptance.json) |
| 75 | [round-75-acceptance.json](round-75-acceptance.json) |
| 74 | [round-74-acceptance.json](round-74-acceptance.json) |
| 73 | [round-73-acceptance.json](round-73-acceptance.json) |
| 72 | [round-72-acceptance.json](round-72-acceptance.json) |
| 71 | [round-71-acceptance.json](round-71-acceptance.json) |
| 70 | [round-70-acceptance.json](round-70-acceptance.json) |
| 69 | [round-69-acceptance.json](round-69-acceptance.json) |
| 68 | [round-68-acceptance.json](round-68-acceptance.json) |
| 67 | [round-67-acceptance.json](round-67-acceptance.json) |
| 66 | [round-66-acceptance.json](round-66-acceptance.json) |
| 65 | [round-65-acceptance.json](round-65-acceptance.json) |
| 64 | [round-64-acceptance.json](round-64-acceptance.json) |
| 63 | [round-63-acceptance.json](round-63-acceptance.json) |
| 62 | [round-62-acceptance.json](round-62-acceptance.json) |
| 61 | [round-61-acceptance.json](round-61-acceptance.json) |
| 60 | [round-60-acceptance.json](round-60-acceptance.json) |
| 59 | [round-59-acceptance.json](round-59-acceptance.json) |
| 58 | [round-58-acceptance.json](round-58-acceptance.json) |
| 57 | [round-57-acceptance.json](round-57-acceptance.json) |
| 56 | [round-56-acceptance.json](round-56-acceptance.json) |
| 55 | [round-55-acceptance.json](round-55-acceptance.json) |
| 54 | [round-54-acceptance.json](round-54-acceptance.json) |
| 53 | [round-53-acceptance.json](round-53-acceptance.json) |
| 52 | [round-52-acceptance.json](round-52-acceptance.json) |
| 51 | [round-51-acceptance.json](round-51-acceptance.json) |
| 50 | [round-50-acceptance.json](round-50-acceptance.json) |
| 49 | [round-49-acceptance.json](round-49-acceptance.json) |
| 48 | [round-48-acceptance.json](round-48-acceptance.json) |
| 47 | [round-47-acceptance.json](round-47-acceptance.json) |
| 46 | [round-46-acceptance.json](round-46-acceptance.json) |
| 45 | [round-45-acceptance.json](round-45-acceptance.json) |
| 44 | [round-44-acceptance.json](round-44-acceptance.json) |
| 43 | [round-43-acceptance.json](round-43-acceptance.json) |
| 42 | [round-42-acceptance.json](round-42-acceptance.json) |
| 41 | [round-41-acceptance.json](round-41-acceptance.json) |
| 40 | [round-40-acceptance.json](round-40-acceptance.json) |
| 39 | [round-39-acceptance.json](round-39-acceptance.json) |
| 38 | [round-38-acceptance.json](round-38-acceptance.json) |
| 37 | [round-37-acceptance.json](round-37-acceptance.json) |
| 36 | [phase-endpoint-36-acceptance.json](phase-endpoint-36-acceptance.json) |
| 35 | [averaged-complex-35-acceptance.json](averaged-complex-35-acceptance.json) |
| 34 | [repair-response-34-acceptance.json](repair-response-34-acceptance.json) |
| 34* | [parallel-schur-response-34-acceptance.json](parallel-schur-response-34-acceptance.json) |
| 33 | [source-ui-33-acceptance.json](source-ui-33-acceptance.json) |
| 33 | [parallel-prime-ui-33-acceptance.json](parallel-prime-ui-33-acceptance.json) |
| 32 | [nested-joint-32-acceptance.json](nested-joint-32-acceptance.json) |
| 31 | [nested-lift-31-acceptance.json](nested-lift-31-acceptance.json) |
| 30 | [top-tail-transfer-30-acceptance.json](top-tail-transfer-30-acceptance.json) |
| 29 | [root-coupled-tail-29-acceptance.json](root-coupled-tail-29-acceptance.json) |
| 28 | [source-tail-28-acceptance.json](source-tail-28-acceptance.json) |

* Round inferred from the filename because the record has no `round` field.

## Reading and replaying

- [Repository overview](../README.md)
- [Research background and early milestones](../docs/RESEARCH.md)
- [Replay guide and historical command catalogue](../docs/REPLAY.md)
- [Continuing the research and preparing a handoff](../docs/WORKFLOW.md)
- [Round-36 handoff](../HANDOFF.md) and [round-36 coordinator prompt](../BRAIN_PROMPT.md): historical snapshots.

Proof notes, exact or interval computations, and floating-point diagnostics carry different kinds of evidence. Indexing a record does not independently validate its mathematics or turn its evidence into a proof of the target.
