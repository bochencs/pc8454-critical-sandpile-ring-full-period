# A quantitative full-period bound using a second height variable

We sharpen the bound on the exceptional residues in the
[finite-size argument](../PC8454_ising_audit/REVIEW.md).
All notation \(H,x,M,P_N\) refers to the [main proof](PROOF.md).
In particular we reflect the ring if necessary, so here \(0<M<N/2\).
We use the deterministic period-divisibility result of §1 there.

Let \(L=\log N\). Use the periodic, untilted initial height
\(V_i=H_i(0)-Mi/N\). Assume for some fixed \(C_1\) that
\[
             |x_i(0)-x_j(0)|\le C_1\sqrt{|i-j|L}
                    \quad(1\le|i-j|\le N).                             \tag{10}
\]
Let \(Q=\min(M,N/2-M)\).
Choose either of the two pairs
\[
         (V^+,J)=(V,M)\quad\text{or}\quad(-V,N/2-M).
\]
Assume
\[
 \begin{split}
 \operatorname{range}(V^+)&\ge R,\qquad R\ge N^{3/2}/L^2,\\
 \operatorname{diam}_{\rm circ}\{i:V_i^+\ge\max V^+-3N\}&\le d,\\
 (2d+2)\big(2+\max_i|x_i(0)|\big)&\le R/10 .                            \tag{11}
 \end{split}
\]
For large \(N\), these conditions imply
\[
                       P_N<N\quad\Longrightarrow\quad Q\le C L^2 .       \tag{12}
\]
The constants in this deterministic statement may depend on \(C_1\).
Using \(R=N^{3/2}/L^2,\ d=N/L^4\), the probability estimates in §3
of the finite-size argument apply to both signs of \(V\). Indeed the
arc exchange changes each difference of minima in exactly the same
way as the difference of maxima, and (10) implies
\(\max|x_i(0)|\le1+C_1\sqrt{NL}\). Thus (12) gives
\[
                  \mathbb P(P_N<N)=O(N^{-1/2}(\log N)^{14}).           \tag{13}
\]
Here the exceptional residues have probability \(O(L^2/N)\), including
zero and \(N/2\), by §5 of the main proof.

## 1. Duality and an almost nondecreasing primitive

In the first case put \(F_i(t)=H_i(t)\). In the second put
\[
                        F_i(t)=(i+t)/2-H_i(t).
\]
In both cases \(F_{i+N}=F_i+J\) exactly and
\(F_i(0)-Ji/N=V_i^+\). The lattice \(\Lambda_s\) is \(\mathbb Z\)
in the first case and \(s/2+\mathbb Z\) in the second.
In either case the value \(F_i(t+1)\) is the average of
\(F_{i-1}(t), F_{i+1}(t)\), rounded **up** to \(\Lambda_{i+t+1}\).
To check the second case, the average before rounding is
\((i+t)/2-(H_{i-1}+H_{i+1})/2\). The two possibilities for the parity
of \(H_{i-1}+H_{i+1}\) give the assertion by (1). Equivalently,
\(K_i(t)=\lfloor F_i(t)\rfloor\) obeys exactly (1) with ordinary integer
rounding, since both inputs and the output lie in the same lattice.
These observations include odd \(N\).

For some integer \(A=O(1+L^2)\) one has
\[
        F_i(t')\ge F_i(t)-A \qquad(t'\ge t\ge0,\ i\in\mathbb Z).          \tag{14}
\]
In the first case this follows from actual monotonicity. For the other
case we give a discrete approximation argument. Let \(m=\lceil C_2 L\rceil\)
with \(C_2\) sufficiently large in terms of \(C_1\), and put
\(S_i=(2m+1)^{-1}\sum_{|j|\le m} F_{i+j}(0)\).
The symmetric average cancels the local linear slope. By (10) the
remaining error is \(O(\sqrt L\,m^{3/2})=O(1+L^2)\) uniformly.
Write \(\Delta S_i=S_{i-1}-2S_i+S_{i+1}\).
Summing the second differences telescopes to a first-difference change
over \(2m+1\) steps. Thus
\[
                 |\Delta S_i|\le C_1\sqrt{L/(2m+1)}\le1/4 .
\]
Take \(a_j\) to be a nearest integer to \(S_{j+1}-S_j\). Define
\[
   U_i=\sup_{j\in\mathbb Z}
     \left\{\lfloor S_j\rfloor+a_j(i-j)-\frac{(i-j)(i-j-1)}2\right\}.
\]
For \(n=i-j\), summing first differences gives
\(|S_i-S_j-n(S_{j+1}-S_j)|\le n(n-1)/8\), including negative \(n\).
Each candidate for \(U_i\) is therefore at most
\(S_i+|n|/2-3n(n-1)/8\), and the term \(j=i\) gives the lower bound
\(\lfloor S_i\rfloor\). Hence this is an attained integer maximum
within a constant of \(S_i\). Since every candidate has second difference
\(-1\), choosing a maximizer at \(i\) shows \(\Delta U_i\ge-1\).

Start (1) from \(U\). Its first step is pointwise at least \(U\),
so the entire evolution is nondecreasing by comparison.
It stays within an integer \(O(1+L^2)\) of the evolution from \(K(0)\)
by comparison with constant integer shifts. Since \(K(t)\) differs
from \(F(t)\) by less than one, (14) follows. We increase \(A\) if
necessary to ensure \(A\ge 4\).

## 2. Two half-line comparisons

Suppose \(Q>100(A+1)\). We prove full period, which gives (12).
Choose the spatial origin at a maximizer of \(F(0)\) within radius \(N/4\)
of a maximizer of \(V^+\), and subtract its initial height. In the new
coordinates \(F_0(0)=0\) and the same lattice convention applies, since
the subtracted constant shifts the lattice by the correct amount.
By (11), after recentering, each centered representative has nonpositive
initial height. Indeed, both the selected site and any larger representative
would have periodic height within \(2N\) of its maximum. Their circular
distances to the original maximizer are at most \(d\). Here \(d<N/4\),
since the range is at most \(N(2+\max|x_i(0)|)\) and (11) holds.
Consequently any larger representative would lie within the search
interval. In particular, if \(j\le0\) has \(F_j(0)>-J\), it is a centered
representative, lies within \(2d\) of zero and satisfies
\[
                   \min_{j\le i\le0}F_i(0)\ge -R/10 .                   \tag{15}
\]
The last bound follows by summing the initial slopes and using (11).

For a nondecreasing \(1/2\)-Lipschitz function \(w\), write
\([w(s)]_s\) for rounding down to \(\Lambda_s\).
Then \([w(i+t)]_{i+t}\) is an exact wave since the two inputs of each
update lie in the output lattice and differ by zero or one.
The same convention with the actual index \(i+T+t\) applies for waves
starting at a later time \(T\).

Use \(b_t=\min_{j\le0}(F_j(t)-j/2)\) and take the first \(T\) with
\(b_T\ge-3N\). Initially \(b_0\le-R+2N\), by testing a minimum of
the periodic part in \((-N,0]\). The increments of \(F\) are at most one.
The lower wave with unrounded values
\(\min(-A,b_0+(i+t)/2)\) is valid on \(i\le0\) by (14).
Hence \(T\) exists, \(T\ge R-5N\), and \(-3N\le b=b_T<-3N+1\).
Let \(B\in(-N,0]\) attain \(b_T\). Then \(F_B(T)=b+B/2\), so \(B<0\).

No \(j\le B\) can have \(F_j(0)>-J\). Otherwise the endpoints of
\([j,0]\) would stay above or equal to \(-J-A\) by (14). By (15) the
lower wave with unrounded values
\(\min(-J-A,-R/10+(i+t)/2)\) starts below the heights on this interval,
and reaches its cap there by \(T\). This contradicts \(F_B(T)<-J-A-1\).
Up to \(T\) the boundary \(F_B(t)\) is at most \(F_B(T)+A<-J\).
Comparing with the rounded constant \(-J+1\) proves
\[
                          F_i(T)\le -J+1\quad (i\le B).                \tag{16}
\]

Apply (14) to the *other* height function, namely \((i+t)/2-F_i(t)\).
Its initial spatial modulus satisfies the same bound. This immediately gives
\[
       F_B(T+t)\le F_B(T)+t/2+E-2,\qquad E=A+2,\quad t\ge0.            \tag{17}
\]
We took \(A\) large enough for both choices of height function.

Starting at \(T\), use a lower wave on \(i\le0\) and an upper wave on
\(i\le B\). Their unrounded values are, respectively,
\[
 \min(0,b+(i+t)/2)-A,\qquad
 \max(-J,b+(i+t)/2+E)+2 .                                              \tag{18}
\]
The lower comparison follows from the definition of \(b\) and (14).
The upper one follows from (16) and (17). Crucially, the error \(E\)
appears only on the rising line. Both comparisons hold until \(t=10N\).

## 3. Excluding short periods

Use the envelope \(w\) of (9) with \(J\) in place of \(M\).
By translating the lower bound of (18) and taking the supremum as in
§4 of the main proof, one obtains at \(t=10N\)
\[
            w(i+t)-A-1\le F_i(T+t)\le w(i+t+2E)+2 .                    \tag{19}
\]
For the upper bound take the translated infimum with \(s=i+t+2E\).
The active indices remain valid since the shift is nonnegative.
The translation of the actual \(F\) adds exactly \(nJ\), even for odd \(N\).
The unit rounding error is absorbed before taking either envelope.
Rounding the two outer functions down to \(\Lambda_{i+T+t}\) gives
exact waves. For the upper comparison this is valid because \(F\)
itself lies in that lattice. Thus at every later time the same real
inequalities hold with one extra unit allowed on the left.

Once \(G\) freezes in (2), \(H_i(t+N)-H_i(t)=M\).
Over a temporal period \(p\) of the orbit, the growth of \(H_i\)
is independent of \(i\) since its second difference vanishes and its
spatial profile is periodic. It is also independent of the late starting
time, since the increments are the firing indicators. Thus \(p\mid N\)
gives growth \(pM/N\) and hence growth \(pJ/N\) for \(F_i\).

If a proper period exists, choose a multiple \(N/3\le q\le N/2\)
by taking \(q=\lfloor N/(2P_N)\rfloor P_N\). Put \(s=-2b\), an integer.
Use (19) and its extension at late times separated by \(q\), choosing
the spatial index so that \(i+t=s\) at the first time.
Since \(w(s+q+2E)\le w(s+q)+E\), this gives
\[
 \frac{Q}{3}
 \le \min\big\{Jq/N,\ (1/2-J/N)(N-q)\big\}
 = qJ/N-w(s+q)+w(s)
 \le A+4+E.
\]
This contradicts \(Q>100(A+1)\), proving (12).
In particular if \(Q>100(A+1)\) and (10) and the range and slope bounds
in (11) hold, a short period requires **both** signs of \(V\) to fail
the diameter bound of (11).
