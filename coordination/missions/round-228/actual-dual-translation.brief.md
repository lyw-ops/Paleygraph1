# R228 actual damped dual maximizers

Read the exported mission, docs/WORKFLOW.md and its hash-bound inputs. Write only research/gpt-actual-dual-translation-228.md. Keep prior artifacts intact.

Use R227: h=tW, t>0, X=j+(H+δK)h/2, Y=j+(H−δK)h/2, ⟨X,f_+⟩=⟨Y,f_-⟩=1. Put L_±=H±δK and U_±=L_±f_±. Since L_+L_-=(1−δ²)H, their cross product is (1−δ²)(⟨f_+,f_-⟩−μ_+μ_-)>0. This yields 1−μ_±>0 separately, so mass imbalance is O(Δ), where Δ=1−(μ_++μ_-)/2.

Check the extension to independently shifted and rescaled rows using weak duality against actual X,Y. Translates need not be even, but the same weak dual inequality applies to them. With a=f_+(s), b=f_-(v), a b>0, test α τ_{−s} f_+ and β τ_{−v} f_- for αβ=1/(ab), with the actual cross term given by the translated overlap and own norms preserved. Also check the unilateral inequality from pairing X with a shifted f_+ and paying the squared displacement ‖L_+(τ_{−s}f_+−f_+)‖². Try one bounded distinct consequence or characterize the surviving branch. Preserve signs, root effects and constants.
