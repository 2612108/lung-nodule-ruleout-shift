"""Bài 8 equations (native Word OMML), in the order of the @EQ lines in manuscript_src.md."""
from omml import v as V, t as T, cat, sub, sup, frac, par, nary, func, hat


def S(b, s): return sub(V(b), V(s))
def ind(x): return cat(T("𝟙"), par(x))
def tilde(x): return f'<m:acc><m:accPr><m:chr m:val="&#771;"/></m:accPr><m:e>{x}</m:e></m:acc>'


that = sub(hat(V("t")), V("α"))
# (1) class-conditional split conformal threshold and its guarantee
eq1 = cat(that, T(" = "), sub(V("s"), par(V("k"))), T(",   "), V("k"), T(" = "), func("floor", par(cat(V("α"), par(cat(sub(V("n"), T("1")), T(" + 1")))))),
          T(",   "), sub(T("Pr"), T("cancer")), par(cat(V("s"), T(" < "), that)), T(" ≤ "), V("α"))
# (2) prevalence (prior) correction of a probability
eq2 = cat(func("logit", tilde(V("p"))), T(" = "), func("logit", V("p")), T(" + "), func("logit", S("π", "D")), T(" − "), func("logit", S("π", "L")))
# (3) endpoints: miss rate and benign rule-out fraction
eq3 = cat(T("Miss"), par(V("t")), T(" = "), frac(T("1"), S("n", "P")), nary("∑", cat(V("i"), T(" ∈ "), V("P")), "", ind(cat(S("s", "i"), T(" < "), V("t")))),
          T(",   RO"), par(V("t")), T(" = "), frac(T("1"), S("n", "B")), nary("∑", cat(V("j"), T(" ∈ "), V("B")), "", ind(cat(S("s", "j"), T(" < "), V("t")))))
# (4) beta-binomial distribution of the miss count
eq4 = cat(V("K"), T(" ∼ BetaBinomial"), par(cat(S("n", "P"), T(", "), V("k"), T(", "), sub(V("n"), T("1")), T(" − "), V("k"), T(" + 1"))))
EQS = [eq1, eq2, eq3, eq4]
