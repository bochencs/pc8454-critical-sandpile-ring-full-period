# PC-8454. Full period on the critical parallel sandpile ring

## Result and scope

Take the uniform law on \(z\in\{0,1,2,3\}^N\) with \(\sum_i z_i=N\).
At each step all sites with at least two grains send one to each neighbor.
Write \(P_N\) for the least eventual temporal period. Then
\[
                       \mathbb P(P_N=N)\longrightarrow 1 .
\]
There is no restriction on the prime factors of \(N\). The same conclusion
at total \(2N\) follows from \(z\mapsto3-z\), which commutes with the update.

The question is the basin conjecture attributed to Dall'Asta in the formal
PC-008454 record. Kuang's Commons #6443
obtained the nearly uniform residue law and a period divisor, including full
period along primes and certain other subsequences. Its record leaves general
composite sizes open. We give all deterministic and probabilistic arguments
used here. The new point is the shape of the eventual wave. Its primitive,
after removing the linear drift and rescaling by the ring size, approaches
a triangular profile with a single maximum, away from exceptional residues.
This controls actual basins, including all transients.

## 1. Integer heights and exact waves

Use coordinates on \(\mathbb Z\) above the ring. Write
\[
 z_i=1+x_{i+1}-x_i,\qquad x_i=H_i-H_{i-1},\qquad
                  H_{i+N}=H_i+M .
\]
These integer primitives exist since \(\sum_i(z_i-1)=0\).
Adding an integer constant to \(x\) normalizes \(M=\sum_{i=0}^{N-1}x_i\)
into \([0,N)\). Thus
\[
                M\equiv-\sum_{i=0}^{N-1}i(z_i-1)\pmod N .
\]
The update preserves \(0\le z_i\le3\). Increasing \(H_i\) by the firing
indicator gives exactly the required update of \(z\). Since
\(-1\le H_{i-1}-2H_i+H_{i+1}\le2\), this means
\[
 H_i(t+1)=\left\lceil\frac{H_{i-1}(t)+H_{i+1}(t)}2\right\rceil .        \tag{1}
\]
In particular the actual heights are nondecreasing in time with increments
zero or one. The right side is order preserving. We can compare solutions
on a finite interval or a half-line if they are ordered initially and at
the boundary at all times in question. This follows by time induction.

For the deterministic argument suppose \(0<M<N/2\).
When \(N/2<M<N\), reflecting \(z_i\) to \(z_{-i}\) corresponds to replacing
\(H_i\) by \(H_{-i}+i\). This changes \(M\) to \(N-M\) and preserves (1)
and the temporal period. The relevant drift is \(\mu=M/N\) after reflection.

For every integer function \(u\) with \(0\le u(s+2)-u(s)\le1\), the wave
\(u(i+t)\) solves (1). In particular, one can round down any nondecreasing
\(1/2\)-Lipschitz real function of \(i+t\). This applies to either the minimum
or the maximum of a constant and a line of slope \(1/2\).

We include a proof that the eventual period divides \(N\). Set
\(G_s(t)=H_{s-t}(t)\) and \(d_s(t)=G_s(t)-G_{s-2}(t)\). Equation (1) gives
\[
 G_s(t+1)=G_s(t)-\lfloor d_s(t)/2\rfloor,\qquad
 d_s(t+1)=\lceil d_s(t)/2\rceil+\lfloor d_{s-2}(t)/2\rfloor.             \tag{2}
\]
On each orbit of the step \(2\) modulo \(N\) the mean of \(d\) is
\(2M/N\in(0,1)\), by telescoping on the lift.

Here is a useful elementary fact. Under
\(v_j'=\lceil v_j/2\rceil+\lfloor v_{j-1}/2\rfloor\)
on a finite cycle, nonnegative integer data of mean greater than one
eventually become strictly positive. Positive sites stay positive.
If a zero survived, there would be no incoming transfer there. Over a
period of the eventual cycle, integrated transfers are constant over edges
by conservation. Thus all would vanish, giving \(v_j\le1\) everywhere.
This contradicts the mean. The same holds if floor and ceiling are
interchanged, by moving one site per step and reversing the orientation.

The maximum of \(d\) cannot increase, and its minimum cannot decrease.
If a maximum \(k\ge2\) persisted, the nonnegative deficits \(k-d\) would
have mean greater than one. They obey one of the two rules just discussed,
according to the parity of \(k\), so the maximum must eventually drop.
For a minimum \(k\le-1\), use \(d-k\) in exactly the same way.
Hence \(d\) eventually takes only values zero and one. Equation (2)
then freezes \(G\). The second differences of its lift are \(N\)-periodic,
so \(P_N\mid N\).

## 2. A deterministic basin criterion

Consider a sequence of initial conditions as \(N\to\infty\).
Suppose for a fixed \(\delta>0\) that
\[
 \delta\le\mu\le1/2-\delta .                                           \tag{3}
\]
Use linear interpolation on spatial meshes of size \(1/N\).
Suppose the periodic functions
\[
 U_N(i/N)=N^{-3/2}(H_i(0)-H_0(0)-\mu i)
\]
converge uniformly to a continuous function on the circle with a unique
maximum. Assume also
\[
 \max_i |x_i(0)|=O(\sqrt N),\qquad
 \max_{|i-j|\le r_N}|x_i(0)-x_j(0)|=o(\sqrt N)
                \quad\text{whenever }r_N=o(N).                          \tag{4}
\]
We will prove \(P_N=N\) for all sufficiently large members of this sequence.

Choose an integer nearest the position of the limiting maximum on the lift,
in lattice units. In the interval of radius \(N/4\) about this integer,
take an actual maximizer of \(H_i(0)\). Recenter the spatial origin there
and subtract its initial height. This gives \(H_0(0)=0\) in the new coordinates.
The chosen site differs from the limiting maximum by \(o(N)\) lattice sites,
because the drift over the interval is \(O(N)\) and the maximum is unique.
In the new coordinates the interpolated \(U_N\) converge to a function
with maximum zero at the origin.

We need the following consequence:
\[
 \text{if }j\le0,\ H_j(0)>-M,\quad
       j=-o(N),\qquad \min_{j\le i\le0}H_i(0)\ge-o(N^{3/2}).           \tag{5}
\]
Indeed the centered representatives near the origin have height at most
zero by our choice of maximizer. Outside a fixed small neighborhood their
heights are less than \(-cN^{3/2}\) for some \(c>0\).
Every centered representative thus has height at most zero.
A point \(j\le0\) lying one or more periods to the left of its centered
representative has height at most \(-M\). The remaining possibilities in
(5) must approach the origin on the circle by uniform convergence and
uniqueness. The interval bound follows from continuity. Both estimates
hold uniformly for the indicated \(j\).

Define
\[
 b_t=\min_{j\le0}\{H_j(t)-j/2\},\qquad T=\min\{t:b_t\ge-3N\}.
\]
The minimum is attained on \(-N<j\le0\), since shifting left by \(N\)
raises the expression by \(N/2-M>0\). Initially \(b_0\le-c'N^{3/2}\)
for some \(c'>0\), by testing a point away from the limiting maximum.
The sequence \(b_t\) is nondecreasing with increments at most one.
Also the exact lower wave
\(\lfloor\min(0,b_0+(i+t)/2)\rfloor\) is below \(H_i(t)\) on \(i\le0\),
using \(H_0(t)\ge0\). Thus
\(b_t\ge \min(0,b_0+t/2)-1\). The stopping time is finite and
\[
 T\ge c''N^{3/2},\qquad -3N\le b=b_T<-3N+1.
\]
Let \(B\in(-N,0]\) be a minimizing integer for \(b_T\). Then
\(H_B(T)=b+B/2<-M\), so \(B<0\).

We claim
\[
                         H_i(T)\le-M\quad(i\le B).                     \tag{6}
\]
If some \(j\le B\) had \(H_j(0)>-M\), both endpoints of \([j,0]\)
would stay at least \(-M\) throughout. Put
\(a=\min_{j\le i\le0}(H_i(0)-i/2)\). By (5), \(a\ge-o(N^{3/2})\).
On this interval the exact wave
\(\lfloor\min(-M,a+(i+t)/2)\rfloor\) starts below the heights and
respects both endpoints. At time \(T\) it equals \(-M\) throughout,
contradicting \(H_B(T)<-M\). Therefore initially all \(i\le B\) have
height at most \(-M\). The boundary \(H_B(t)\) stays below \(-M\) until
\(T\) by time monotonicity. Comparison with a constant proves (6).

## 3. Controlling the low boundary

For \(0\le t\le10N\) we claim the uniform estimate
\[
                   H_B(T+t)\le H_B(T)+t/2+o(N).                        \tag{7}
\]
First, (4) persists uniformly over time. The rule for \(d\) in (2) is
order preserving, commutes with all spatial translations and commutes
with addition of even integers. Its values stay between the initial
minimum and maximum. Thus for any integer shift \(r\),
\[
 \sup_s |d_{s+r}(t)-d_s(t)|
        \le \sup_s |d_{s+r}(0)-d_s(0)|+2
\]
by rounding the initial absolute bound up to an even integer.
Since \(d_{i+t}(t)=x_i(t)+x_{i-1}(t)\) and
\(|x_i(t)-x_{i-1}(t)|\le2\), both assertions of (4) follow at every time,
with uniform bounds and errors.

The minimum defining \(B\) can be tested at \(B-1\) and \(B+1\), since
\(B<0\). Consequently \(x_B(T)\le1/2\le x_{B+1}(T)\), so both slopes
are bounded in absolute value by two. It follows that
\(\max_{|i-B|\le N^{3/4}+1}|x_i(T)|=o(\sqrt N)\).
For ordinary simple symmetric random walk \(S_t\) started at zero,
rounding in (1) adds at most \(1/2\) at each step. Iteration gives
\[
 H_B(T+t)\le t/2+\mathbb E H_{B+S_t}(T).
\]
On \(|S_t|\le N^{3/4}\) the absolute height difference is at most
\(o(\sqrt N)|S_t|\). Outside use \(O(\sqrt N)|S_t|\).
The bounds \(\mathbb E|S_t|\le\sqrt{10N}\) and
\(\mathbb E[|S_t|\mathbf1_{\{|S_t|>N^{3/4}\}}]\le10N^{1/4}\)
prove (7).

## 4. Matching the two wave bounds

Take nonnegative integers \(e_N=o(N)\) large enough to absorb the error
in (7) and one unit of rounding. For \(0\le t\le10N\), comparison gives
\[
 \begin{array}{ll}
 H_i(T+t)\ge \lfloor\min(0,b+(i+t)/2)\rfloor, & i\le0,\\
 H_i(T+t)\le \lfloor\max(-M,b+(i+t)/2)\rfloor+e_N, & i\le B.
 \end{array}                                                           \tag{8}
\]
The lower initial bound uses the definition of \(b\), and its boundary
uses \(H_0\ge0\). The upper initial bound is (6). At its boundary
\(b+(B+t)/2=H_B(T)+t/2\), so (7) gives the desired comparison.

Put \(s=i+t\), \(D=N/2-M>0\), and \(l_n(s)=b+s/2-nD\).
Shifting (8) by \(nN\) adds \(nM\). Thus a lower bound is the floor of
\(\min(nM,l_n(s))\) when \(i\le nN\), and an upper bound is the floor
of \(\max((n-1)M,l_n(s))\) plus \(e_N\) when \(i\le B+nN\).
As real functions the corresponding envelopes agree:
\[
 w(s)=\sup_{n\in\mathbb Z}\min(nM,l_n(s))
     =\inf_{n\in\mathbb Z}\max((n-1)M,l_n(s)).                          \tag{9}
\]
Indeed, set \(k=\lfloor(s+2b)/N\rfloor\) and \(r=s+2b-kN\in[0,N)\).
The supremum uses only \(k,k+1\), and the infimum uses only \(k+1\).
Both sides equal
\[
                    w(s)=kM+\max(0,r/2-D).
\]
At \(t=10N\) one has \(kN>i+10N+2b-N\ge i+3N\).
Hence the necessary half-line conditions all hold. We obtain
\[
 \lfloor w(i+t)\rfloor\le H_i(T+t)\le
                 \lfloor w(i+t)\rfloor+e_N\qquad(t=10N).
\]
Since \(w\) is continuous, nondecreasing and \(1/2\)-Lipschitz,
both bounds are exact waves. Comparison on the full line extends the
inequalities to **every** \(t\ge10N\), with the same error.

Write \(p=P_N\mid N\). Once the orbit is periodic, \(H_i(t+p)-H_i(t)\)
has zero second difference in \(i\) and is \(N\)-periodic in \(i\).
It is therefore a constant. It is also independent of \(t\) since the
increments are the firing indicators. By (9) and \(w(s+N)=w(s)+M\)
the time-averaged growth rate is \(\mu\) at each site, so this constant is
\(p\mu\). If \(p<N\), choose a multiple \(q\) of \(p\) in \([N/3,2N/3]\).
Such a multiple exists for every proper divisor. Taking the wave bounds
at two late times \(q\) apart gives
\[
                  |w(s+q)-w(s)-\mu q|\le e_N+1
                         \qquad (s\in\mathbb Z).
\]
Take \(s=-2b\), an integer by definition. At this point \(w(s)=0\)
and
\[
   \mu q-w(s+q)
      =\min\big\{\mu q,\ (1/2-\mu)(N-q)\big\}
      \ge \delta N/3 .
\]
This contradicts \(e_N=o(N)\). The deterministic criterion is proved.

## 5. Random initial heights

Use independent variables \(Z_i\) on \(\{0,1,2,3\}\) with weights
proportional to \(\lambda^j\) at \(j\), choosing the unique \(\lambda>0\)
giving mean one. Existence and uniqueness follow from the positive
derivative of the mean with respect to \(\log\lambda\) and its endpoint
limits. Conditional on \(\sum_i Z_i=N\), the law is exactly the uniform
law in the problem. Denote the unconditioned variance by \(\sigma^2>0\).

First, \(M\) is asymptotically uniform modulo \(N\), with exponentially
small total variation error. For completeness let
\(\phi(\theta)=\mathbb E e^{i\theta(Z_0-1)}\).
For nonzero \(k\bmod N\), Fourier inversion for the conditioning event
bounds the unnormalized residue Fourier coefficient by
\[
             \sup_\theta \prod_{j=0}^{N-1}
                         |\phi(\theta-2\pi k j/N)|.
\]
The arguments form repetitions of a rotated regular polygon of order at
least two. Their average cosine is zero, so at least one third have cosine
at most \(1/2\). On this compact arc \(|\phi|\) has maximum strictly less
than one because the distribution has span one. The product is
exponentially small. The lattice local central limit theorem gives
conditioning probability asymptotic to \(1/(\sigma\sqrt{2\pi N})\).
Fourier inversion on the finite cyclic group gives the asserted error.
Consequently, for fixed \(0<\delta<1/4\), after reflection the probability
of failing (3) is at most \(4\delta+o(1)\), including the exceptional
residues zero and \(N/2\).

Under the conditioned law, let \(S_j=\sum_{i=0}^{j-1}(Z_i-1)\).
The linearly interpolated \(S_{\lfloor Nt\rfloor}/\sqrt N\) converge
in law on \(C[0,1]\) to \(\sigma B(t)\) for a standard Brownian bridge \(B\).
Here and below interpolation uses the displayed values at mesh points.
For clarity, the lattice local central limit theorem applied to each
successive time increment and the final return gives the Gaussian bridge
finite-dimensional limits by Riemann sums on bounded sets. Tightness
follows from the ordinary functional central limit theorem. Indeed the
conditioned law on the first \(\lceil N/2\rceil\) increments has bounded
density relative to the unconditioned law, by the uniform \(O(N^{-1/2})\)
upper bound for the remaining return probability divided by the return
probability at \(N\). Reversal gives tightness on the other half. These
facts also justify restricting the Riemann sums to bounded sets first.

The initial slopes satisfy
\(x_j(0)=S_j-N^{-1}\sum_{k=0}^{N-1}S_k+M/N\).
Therefore the limiting centered height primitive is
\[
      U(t)=\sigma\left(\int_0^t B(u)\,du-t\int_0^1 B(u)\,du\right).
\]
This follows by the Riemann sums for \(H_j-H_0\). Both the slopes scaled
by \(\sqrt N\) and the height primitive scaled as in §2 converge jointly
in the uniform topology. The negligible constant \(M/(N\sqrt N)\) needs
no independence from the bridge.

Almost surely \(U\) has a unique maximum on the circle.
For disjoint closed arcs with rational endpoints choose a smooth periodic
function \(h\) equal to one on the first and zero on the second.
Represent \(B(u)=W(u)-uW(1)\) using standard Brownian motion \(W\), and
put \(X=\int_0^1 h''(u)\,dW(u)\). This is nondegenerate normal and
\[
 \operatorname{Cov}(B(u),X)=h'(u)-h'(0),\qquad
 \operatorname{Cov}(U(t),X)=\sigma(h(t)-h(0)).
\]
Subtracting the Gaussian projection on \(X\) leaves a continuous process
independent of \(X\), by first testing a countable dense set.
Given that process, the difference of the two arc maxima is a fixed
number plus \(\sigma X/\operatorname{Var}X\). The tie probability is zero.
Countably many such arc pairs separate every two distinct points.

Finally use the Skorokhod representation theorem for the converging
interpolated bridge paths to work with almost sure uniform convergence.
The initial configuration is recovered from its mesh increments, so this
coupling preserves all events considered here. On almost every coupled
sequence (4) holds by uniform convergence to a continuous periodic
slope function. The primitive has the unique limiting maximum just proved.
Along any subsequence satisfying (3) after reflection, pass separately to
the unreflected and reflected indices. Reflection replaces the limiting
primitive by \(U(-t)\) and preserves (4). Thus the deterministic criterion
applies on both sets of indices. By bounded convergence the probability
of a short period **and** (3) tends to zero. The unrestricted limsup is at
most \(4\delta\), and \(\delta\downarrow0\) proves the assertion.
