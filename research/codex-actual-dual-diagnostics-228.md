# Finite damped dual diagnostics for R228

The [diagnostic script](paley-228-actual-dual-diagnostics.py) solves the R227 mass-one convex primal with SciPy SLSQP in an orthonormal basis of even rows. It reads its numerical multipliers as one candidate KKT dual pair. For a bulk constraint imposed on one representative per inversion orbit, the multiplier is divided by orbit size before lifting to a full row. The gradient of the root constraint is adjusted for the difference between \(u_0-\sqrt{4+\delta^2(Ku)_0^2}\) and the root product constraint in the R227 audit.

In the [eight saved rows](paley-228-actual-dual-diagnostics.jsonl), the largest root-product, complementarity, or scalar primal–dual gap residual is below \(3.0\times10^{-14}\). The largest stationarity residual is \(1.1\times10^{-7}\) after rounding upward to two significant figures. These are floating-point checks without outward error bounds.

The five prime samples \(13,101,197,401,997\) have sampled maxima of \(f_{\pm,i}/f_{\pm,0}\) over all bulk sites of at most \(0.166\). Samples \(7^2,11^2,19^2\) have \(3,5,9\) bulk sites on one row at or above \(1-\Delta\) times its mark. The illustrative threshold is \(1-\Delta\), whereas the R228 asymptotic result uses \(1-o(\Delta)\) on a critical failing family. These sampled pairs do not determine all finite dual optima or any uniform prime behavior. They motivate considering the isolated-root branch explicitly.

~~~sh
PYTHONPATH="$PWD/python" OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -B research/paley-228-actual-dual-diagnostics.py --primes 13 101 197 401 997 --square-roots 7 11 19
~~~
