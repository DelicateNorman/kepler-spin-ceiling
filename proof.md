# A ceiling for spin from repeated Kepler passages

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)  
Equal proposers. New problem with partial results for review.

## 1. How fast can a body initially at rest spin up?

Hold the periapsis distance and central mass fixed and increase the eccentricity towards one. The time $P$ between torque pulses diverges, but the duration of a strong pulse stays of order one. Let $M(e)$ be the supremum of the prograde spin rate at **any subsequent apoapsis** over initial orientations at rest at periapsis, in the units and planar restricted model of Section 2.

**Question.** With natural logarithms, is
$$
 \lim_{e\uparrow 1}\frac{M(e)}{\log P}=\frac{3}{4\sqrt2}\,?
$$

Our bounds for the continuous equation are:

* $M(e)$ is finite for every fixed $0<e<1$. Its limsup after division by $\log P$ is at most the displayed constant. There is a separate logarithmic bound in the number of revolutions, uniform near $e=1$.
* For every $0.999\le e<1$, an initial orientation at rest gives an apoapsis spin greater than $4.04/\sqrt2$, over 2.02 times the periapsis orbital angular speed. In fact one can prescribe infinite walks among fifteen spin levels with small errors.
* A high-frequency calculation for a freely rotating body on a single parabolic pass has the exponential rate underlying the ceiling. It does not prove matching transport at fixed triaxiality.

Our upper argument uses analyticity and an invariant-curve theorem. The lower argument uses interval integration and simultaneous matching of angles and velocities. Neither replaces successive orientations by independent random draws. We do not even prove that $M(e)$ tends to infinity.

\newpage

## 2. Fixing the units and the initial ensemble

Take the periapsis distance and gravitational parameter equal to one. Write $\delta=1-e$, let time $s$ run from periapsis, and define eccentric anomaly $E$, radius $r$ and true anomaly $f$ by
$$
 \begin{aligned}
 P&=2\pi\delta^{-3/2},\qquad E-e\sin E=\delta^{3/2}s,\\
 r&=(1-e\cos E)/\delta,\qquad
 e^{if}=\frac{\cos E-e+i\sqrt{1-e^2}\sin E}{1-e\cos E}.
 \end{aligned}
$$
Here the exponential denotes the complex exponential. Equivalently $r=(1+e)/(1+e\cos f)$ and $f'=\sqrt{1+e}/r^2$. The angle $\theta$ is inertial, measured from the periapsis direction. With principal moments $A<B<C$ take $(B-A)/C=1/5$ as in a model in [3]. Use the Hamiltonian
$$
 H=\tfrac12 p^2+V,\qquad
 V(\theta,s)=-\frac{3}{20r^3}\cos(2\theta-2f).
$$
Thus $\theta'=p$, $p'=0.3\,r^{-3}\sin(2f-2\theta)$, the prescribed-orbit equation [1, Eq. (1)]. There is no dissipation, breaking criterion, orbital feedback or out-of-plane motion. The torque is periodic in $\theta$ modulo $\pi$; we can also work on the double cover modulo $2\pi$.

Set $p(0)=0$. Define $M_N(e)$ by maximizing $p((j+1/2)P)$ over all $\theta(0)$ and $0\le j<N$, and $M(e)=\sup_{N\ge1}M_N(e)$. This fixes the initial spin independently of eccentricity and gives no credit for a peak inside a pulse.

\newpage

## 3. Analyticity with a long real period

Let $a_*=2\sqrt2/3$. Fix $0<a<a_1<a_*$. For $e$ sufficiently close to one, $V$ is analytic for $|\operatorname{Im}s|\le a_1$, with an integral bound over a horizontal period independent of $P$. We give details because a bound proportional to $P$ here would weaken the ceiling.

Choose $0<b<\sqrt2$ with $b-b^3/6>a_1$. Put $h=b\sqrt\delta$. For small $\delta$,
$$
 h-e\sinh h>a_1\delta^{3/2},\qquad e\cosh h<1.
$$
This follows by expanding at zero. Thus $E\mapsto\delta^{3/2}s+e\sin E$ preserves the closed strip of height $h$ on either side and is a strict contraction there. Its fixed point is analytic by implicit differentiation and shifts by $2\pi$ after one period.

Write $E=X+iY$, $|X|\le\pi$ modulo a period and $D=1-e\cos E$. Uniformly,
$$
 \operatorname{Re}D\ge c(\delta+X^2),\quad |D|\le C(\delta+X^2),\quad
 |\cos E-e|+\sqrt{1-e^2}|\sin E|\le C(\delta+X^2).
$$
For the first use $1-e\cosh Y+e\cosh Y(1-\cos X)$; for the others use $Y^2\le b^2\delta$ and $\sqrt\delta |X|\le(\delta+X^2)/2$.

Both $e^{if}$ and $e^{-if}$, continued by the two signs in Section 2, are therefore bounded. No complex branch for $f$ itself is needed. The only angular harmonics in $V$ have indices $k=\pm2$.

\newpage

## 4. Two Fourier bounds

Along a horizontal line, implicit differentiation gives
$$
 \frac{d\operatorname{Re}s}{dX}
 =\frac{|D|^2}{\delta^{3/2}\operatorname{Re}D}
 \le C\frac{\delta+X^2}{\delta^{3/2}} .
$$
The derivative is positive and $X$ advances exactly one turn. Each angular coefficient of $V$ thus has horizontal integral of its absolute value bounded by
$$
 C\delta^{3/2}\int_{-\pi}^{\pi}(\delta+X^2)^{-2}\,dX\le C' .
$$
Use Fourier functions $\exp(i k\theta+i\nu_n s)$ with $\nu_n=2\pi n/P$. Shifting the contour to the appropriate side gives
$$
 |V_{kn}|\le (C/P)\exp(-a_1|\nu_n|).
$$
The factor $1/P$ is essential.

For functions also depending on a complex parameter $v$ in a specified disk, let $d_{kn}=\sup_v |F_{kn}(v)|\exp(\sigma |k|+a|\nu_n|)$ for some fixed $\sigma>0$. Use the norm
$$
 \|F\|=\sum_{k,n}d_{kn}+P\sup_{k,n}d_{kn}.
$$
It is submultiplicative by the triangle inequality for the weights and the sum-times-supremum convolution bound. We work with bounded holomorphic coefficients and even $k$, a complete space under this norm. The geometric series in $n$ shows $\|V\|\le C$ uniformly. The same bounds with some smaller positive strip hold for any one fixed eccentricity: choose $h>0$ small so $e\cosh h<1$ and $h-e\sinh h>0$.

\newpage

## 5. Remove the low temporal frequencies

Let $W$ be a large positive spin and take $|v-W|<4$. Fix $0<\beta<1$ and $K=2\beta W$. Put $m(\nu)=1$ for $|\nu|\le K$, decreasing linearly to zero at $K+1$ and zero beyond. For $k\ne0$ define
$$
 U_{kn}=-\frac{k\,m(\nu_n)}{kv+\nu_n}
           \big(V+U^2/2\big)_{kn},\qquad U_{0n}=0 .
$$
The multiplier is defined as zero off the support. On the support, $|k|\ge2$ gives
$$
 |kv+\nu_n|\ge |k|(W-4)-(2\beta W+1)
 \ge c_\beta |k| W
$$
for large $W$. In the norm of Section 4 this is a contraction on a ball of radius $C_\beta/W$: the quadratic term has norm at most $\|U\|^2/2$ and Lipschitz constant at most the radius. Choose the constant to include twice the image of zero, then take $W$ large. The solution is real on real inputs by conjugation symmetry.

Let $S$ be its zero-angular-mean primitive, $S_\theta=U$. Put $G=V+U^2/2$. The Fourier equations say exactly
$$
 S_s+vS_\theta+G=G_0(v,s)+R(\theta,v,s),
$$
where $G_0$ is angular average and $R$ consists of the other angular modes of $G$ multiplied by $1-m(\nu_n)$. This is a Hamilton–Jacobi equation with a remainder. No division was made at high temporal frequencies close to a spin resonance.

We next bound both terms by integrals in real time, retaining exponential smallness without a factor of the long orbital period.

\newpage

## 6. Integral estimates on the strip

For $|\operatorname{Im}\theta|\le\sigma$ and $|\operatorname{Im}s|\le a$, use the shifted coefficients of $U$. At either time height $\pm a$ the envelope
$$
 B(s)=\sum_k e^{\sigma|k|}|U_k(v,s\pm ia)|,\qquad s\in\mathbb R
$$
bounds the angular supremum. For fixed $v$ write $D_k=\sum_n d_{kn}$ with the weights from Section 4 applied to $U$. Parseval and Minkowski give
$$
 \|B\|_{L^2(0,P)}
 \le\sum_k\left(P\sum_n d_{kn}^2\right)^{1/2}
 \le\sqrt P\sum_k\sqrt{D_k\sup_n d_{kn}} .
$$
To keep the angular sum uniform, use a slightly smaller angular strip $\sigma'<\sigma$ in the envelope, inserting $e^{-(\sigma-\sigma')|k|}$ in this last sum. Since both $D_k$ and $P\sup_n d_{kn}$ are bounded by $C/W$, this gives $O(W^{-1})$ there. The same holds on the real time line.

Thus $G$ has integrated angular supremum $O(1)$ on each line by Section 4 and $G_0$ has bound $O(W^{-2})$ since $V$ has zero angular average. In these integral estimates the supremum over $|v-W|\le3$ may also go inside: Cauchy's formula bounds this supremum by a fixed multiple of the average on $|v-W|=7/2$. Integrate the bound for each such $v$ and use Fubini.

All integrals in this argument are **unnormalized** over one period. Uniform boundedness in a complex strip alone would only give an integral estimate growing with $P$.

\newpage

## 7. A frequency cutoff with uniform cost

Write $\chi(t)=\min(1,\max(0,t))$. On positive frequencies the high part is obtained from the line $s-ia$ by multiplying its Fourier coefficients by
$$
 \chi(\nu-K)e^{-a\nu}=e^{-aK}\psi(\nu-K),
 \qquad \psi(t)=\chi(t)e^{-at}.
$$
On negative frequencies use $s+ia$ and replace $\nu$ by $-\nu$. The zero frequency does not contribute.

The inverse Fourier transform of $\psi$ is integrable: the function is continuous and integrable and its distributional second derivative is a finite measure, so the transform is $O((1+|s|^2)^{-1})$. Translation in frequency and reflection preserve its integral norm. For clarity, use the transform $\widehat k(\nu)=\int k(s)e^{-i\nu s}ds$. Periodizing its inverse kernel to period $P$ and convolving with ordinary integration over one period gives exactly the required sampled multiplier at $\nu_n$. The periodized kernel's integral norm is at most the real-line norm by the triangle inequality.

Applying this to the nonzero angular part of $G$ and using Section 6 yields
$$
 \int_0^P \sup_{\theta,v}|R(\theta,v,s)|\,ds
 \le C e^{-2a\beta W},
$$
with angular strip $\sigma'$ and $|v-W|\le3$. This proof uses a ramp of fixed width in **physical frequency**, not in the integer mode number $n$. It is why the estimate is uniform even when the frequencies become densely spaced.

On smaller fixed domains the same estimates for $G_0,R$ hold for any fixed number of angular and parameter derivatives, by Cauchy's formula. No differentiation in time of the remainder is needed for the return-map estimates.

\newpage

## 8. A periodic canonical change of variables

Use the time-dependent generating function $\theta v+S(\theta,v,s)$. With new angle $\phi$, the transformation is
$$
 p=v+U(\theta,v,s),\qquad \phi=\theta+S_v(\theta,v,s).
$$
On fixed smaller complex domains $U,S$ and their first few angular and parameter derivatives are $O(W^{-1})$. This follows from Section 5 and Cauchy estimates, since the angular primitive divides only by nonzero integer indices. Therefore one can solve uniquely for $\theta$ near $\phi$ by contraction. For real $\theta,p$ with $|p-W|\le1$ one can likewise solve for $v$ near $p$.

Adding the time derivative of the generating function to the original Hamiltonian and using Section 5 gives
$$
 \mathcal H=\tfrac12 v^2+G_0(v,s)+\mathcal R(\phi,v,s),\quad
 \mathcal R=R(\theta(\phi,v,s),v,s).
$$
The change has period $P$ in time. On a fixed strip $|\operatorname{Im}\phi|\le b_0$ and disk $|v-W|\le2$ we have
$$
 \int_0^P\sup |(G_0)_v|\,ds\le C W^{-2},\qquad
 \int_0^P\sup (|\mathcal R_v|+|\mathcal R_\phi|)\,ds\le C e^{-cW}
$$
with $c=2a\beta$. Indeed the substitution stays in the preceding domains with a fixed reserve and we may then differentiate on a smaller domain.

In particular the change of $v$ while inside the strip over any interval of length at most $P$ is bounded by $C e^{-cW}$, even for a partial orbit. The original spin differs from $v$ by $O(W^{-1})$; we will use the latter discrepancy only at endpoints.

\newpage

## 9. A finite-time consequence

For any fixed $0<c<2a_*$ take $a,\beta$ with $2a\beta=c$ as above. Suppose a trajectory from rest reaches a large spin $V_*$ by time $NP$. Set $W=V_*-1/2$. Between the last crossing of $W-1/2$ before the first hit and the hit itself, the trajectory remains in the real domain of the transformation. Its $v$-coordinate changes by at least $1-O(W^{-1})$.

The interval is covered by at most $N+1$ pieces of length at most $P$. Applying Section 8 on each, with the **same** periodic change throughout, gives
$$
 \tfrac12\le C(N+1)e^{-cW}
$$
for $W$ large. Thus for all $N\ge1$ and $e$ sufficiently close to one,
$$
 \sup_{\theta(0),\,0\le s\le NP}p(s)
 \le C_c+\frac{1}{c}\log(N+1).
$$
The constants here are independent of $e$ and $N$; the threshold for eccentricity may depend on $c$. Taking $C_c$ larger covers small $W$. In particular the estimate also bounds $M_N(e)$.

The original and new momenta should not be interchanged in a telescoping estimate with a fresh error of order $1/W$ per turn. At exponentially long times such an error would overwhelm the stated bound.

This estimate does not suffice to control $M(e)$, since $N$ is unrestricted. A different consequence of the same coordinate system provides a barrier for **all** times. The large twist in a return time of length $P$ is the price to be paid there.

\newpage

## 10. A twist map on a fixed annulus

Start at apoapsis. For the return after $P$ put
$$
 X=\phi/(2\pi)\pmod 1,\qquad Y=P(v-W)/(2\pi),\qquad -1\le Y\le1.
$$
Consider the regime $W\to\infty$ and $P e^{-cW}\to0$. The return map has lift
$$
 X_1=X+PW/(2\pi)+Y+E_1,\qquad Y_1=Y+E_2,
$$
where
$$
 \|E_1\|_{C^4}+\|E_2\|_{C^4}\le C(W^{-2}+P e^{-cW}).
$$

To verify the differentiability estimate, start on a fixed small complex neighbourhood of this real annulus. The free orbit has $v$ within distance $1+\epsilon$ of $W$ since $P\ge2\pi$. Its imaginary angular displacement over the entire interval is at most $2\pi|\operatorname{Im}Y|$. Choose the neighbourhood so the free orbit stays well inside the strip of Section 8.

Up to a first exit, the deviation of $v$ from its initial value is at most $C e^{-cW}$. Integrating the angle equation gives deviation from free motion at most $C(P e^{-cW}+W^{-2})$, including the integral of the velocity error. For large $W$ a first exit is thus impossible. Analytic dependence on the initial conditions and Cauchy estimates on a smaller fixed neighbourhood yield the asserted $C^4$ bound, including the factor $P$ from rescaling the final momentum.

The free angle may advance by many turns; only its imaginary part matters to the analytic estimates. There is no assumption of nonresonance on $PW/(2\pi)$.

\newpage

## 11. All-time barriers

We use the invariant-curve theorem in [5, Section 4, Theorem 2], with twist parameter one and twist function $Y$ on $[-1,1]$. In this specialization a sufficiently small $C^4$ perturbation of $(X+\omega+Y,Y)$ with the intersection property has an essential invariant curve. The smallness threshold is independent of the constant translation $\omega$.

The map has the intersection property. The Hamiltonian flow is exact symplectic, so it preserves $\oint v\,d\phi$ for essential closed smooth curves in the chart. The rescaling only multiplies areas by a constant and subtracts a constant times the winding number from the action integral. Disjoint essential curves, one the image of the other, would bound an annulus of positive area, contradicting exactness. For Jordan curves the same follows by smooth approximation inside disjoint neighbourhoods if disjointness were to hold.

Section 10 therefore provides an invariant essential curve. In the original apoapsis section it lies at
$$
 p=W+O(P^{-1}+W^{-1}).
$$
The full physical return map preserves the ends of the cylinder: the momentum change in one period is bounded independently of initial spin by integrating the absolute torque. Hence points below the curve stay below. The first apoapsis from rest has uniformly bounded spin by Sections 3–4 (or direct integration in true anomaly).

For fixed $e<1$ use its own positive strip width and take $W$ large. This proves finiteness. For the limit, choose any $\gamma>1/(2a_*)$ and then $c<2a_*$ with $c\gamma>1$. Setting $W=\gamma\log P$ gives $P e^{-cW}\to0$. Consequently
$$
 \limsup_{e\uparrow1}M(e)/\log P\le 1/(2a_*)=3/(4\sqrt2).
$$

\newpage

## 12. Why test this particular coefficient?

On a parabolic passage put $u=\tan(f/2)$. Then $r=1+u^2$, $s=\sqrt2(u+u^3/3)$. As a diagnostic, evaluate the torque on a **free** spin $\theta=\theta_0+Ws$. The integrated spin change in that approximation is $-0.3$ times the imaginary part of $e^{2i\theta_0}I(W)$, where
$$
 I(W)=\sqrt2\int_{\mathbb R}
  \frac{\exp(i\lambda(u+u^3/3))}{(1+iu)^4}\,du,\qquad
 \lambda=2\sqrt2 W.
$$
Here $e^{if}=(1+iu)/(1-iu)$. This integral also represents the first variation in the torque coefficient, by dominated convergence of the integrable torque envelope for free initial data specified at zero.

For $\lambda>1$ shift the contour up to height $1-1/\sqrt\lambda$, staying below the pole at $i$. The vertical sides vanish at infinity by the fourth-power denominator and the nonpositive quadratic-in-real-part exponent at these heights. Substitute $u=i+w/\sqrt\lambda$:
$$
 I(W)=\sqrt2\,\lambda^{3/2}e^{-2\lambda/3}
 \int_{\mathbb R-i} w^{-4}\exp(-w^2+iw^3/(3\sqrt\lambda))\,dw .
$$
On $w=x-i$ the real exponent is $1-x^2+(3x^2-1)/(3\sqrt\lambda)$, giving Gaussian domination as $\lambda\to\infty$. Twice integrating by parts gives $\int_{\mathbb R-i}w^{-4}e^{-w^2}dw=4\sqrt\pi/3$. Thus the exponential is exactly $e^{-2a_* W}$ in this test. A fixed-strength nonlinear passage may change the kick. Nonzero linear response does not prove that it can be accumulated by a single orbit.

\newpage

## 13. A lower bound for an explicit eccentricity range

From now on $0.999\le e<1$. Set
$$
 y=\sqrt2\,p,\quad \eta=(1-e)/(1+e)\le1/1999,\quad
 \mu=\sqrt{1+\eta}.
$$
Use the outgoing half of the orbit and $u=\tan(f/2)\ge0$. With $b=1+u^2$ and $d=1+\eta u^2$ we have
$$
 r=b/d,\qquad ds/du=\sqrt2\mu b/d^2.
$$
Put $X=4\arctan u-2\theta$. Direct substitution in Section 2 gives
$$
 \frac{dX}{du}=\frac4b-2\frac{\mu b}{d^2}y,\qquad
 \frac{dy}{du}=\frac35\frac{\mu d}{b^2}\sin X .
$$
At $u=0$ use $X=-2\theta$ and the chosen periapsis rate $y$. We include $\eta=0$ in the interval checks on $[0,4]$ but use only elliptic orbits in the return argument.

Denote by $(\Theta^\pm,Y^\pm)$ the **lifted angle and scaled rate** at times $\pm P/2$ relative to these periapsis data. The lift starts at the specified real angle, with no reduction. Reflection in time and angle preserves the equation because $f$ is odd and $r$ even. In particular $Y^-(\theta,y)=Y^+(-\theta,y)$, and $\Theta^-(\theta,y)=-\Theta^+(-\theta,y)$.

The lower construction will prescribe a sequence of apoapsis rates. A separate variable controls each incoming or outgoing rate in the intermediate periapsis data. The long flight times help match the angles; no independent choice of orientation during a physical trajectory will be allowed.

\newpage

## 14. Two uniform tail estimates

First, the error in using $y(U)$ for $Y^+$, for $U>0$, is at most
$$
 T(U)=0.601\left(\frac1{3U^3}+\frac1{1999 U}\right).
$$
Indeed $3\mu/5<0.601$ and $d/b^2\le u^{-4}+\eta u^{-2}$. Thus $T(4)<0.00321$.

Second, when $|\theta|\le1.5$ at periapsis we claim
$$
 \left|\frac{\pm 2\sqrt2}{P}\Theta^\pm-Y^\pm\right|<0.0001 .
$$
For the outgoing sign, subtract the final rate from the time average and use integration by parts. The error is bounded by
$$
 \frac{2\sqrt2|\theta|}{P}+\frac{2}{P}
 \int_0^\infty s(u)|dy/du|\,du .
$$
Through $u=100$, $s(u)\le1.42u(1+u^2)$ by Section 13. The integral on this part is at most
$$
 0.86\int_0^{100}\left(\frac{u}{1+u^2}+\eta u\right)du
 \le 0.86\left(5+\frac{5000}{1999}\right).
$$
Here $\log(10001)<10$. On the rest use $s\le P/2$, giving at most $T(100)$ after multiplication by $2/P$. Since $P>198000$, the entire error is below $0.00009$. The incoming sign follows by reflection.

These deliberately coarse estimates are uniform over the periapsis rates. In particular, a small final-rate error need not be multiplied by an unbounded time to obtain an angular error: the matching equations will be divided by $P$.

\newpage

## 15. Fourteen transition squares

Use these levels in the scaled rate $y$, in increasing order from $\ell_0$ to $\ell_{14}$:
$$
\begin{gathered}
 0.26,\ 0.46,\ 0.90,\ 1.48,\ 2.06,\ 2.50,\ 2.86,\ 3.14,\\
 3.34,\ 3.51,\ 3.65,\ 3.77,\ 3.87,\ 3.96,\ 4.04 .
\end{gathered}
$$
For the edge from $\ell_j$ to $\ell_{j+1}$ use row $j$ of **chain.json**, a list of six integers $(a,b,c,d,r,t)$. On the square $-1\le g,h\le1$ use periapsis data
$$
 (\theta,y)=10^{-6}(a+cg+dh,\ b+rg+th).
$$
For example row zero is $(-805059,308317,107443,-39311,-57009,30819)$. All these angles have absolute value less than 1.5.

**Certified signs.** Uniformly for the whole eccentricity range,
$$
\begin{aligned}
 g(Y^--\ell_j)&>0.00078 &&(g=\pm1),\\
 h(Y^+-\ell_{j+1})&>0.00078 &&(h=\pm1).
\end{aligned}
$$
The signs hold for every value of the other parameter. The reversed edge is obtained by swapping $g,h$ in the data and negating the angle, by Section 13.

For a first half-passage from rest, take $\theta=-0.4+0.3h$ and $y=0$. Then $h(Y^+-\ell_0)>0.00078$ at both endpoints. We give the computer-assisted proof next. These are boundary signs, not claims about every point of a square reaching its target speed.

\newpage

## 16. Validating a trajectory segment

**cross.py** uses 112-bit Arb ball arithmetic. Divide $0\le\eta\le1/1999$ into four equal closed intervals and integrate on $[0,4]$ in 192 equal steps. For an interval of initial data and a step of size $H$, enclose the Taylor expansion through order 8 at its left endpoint, with the coefficient of order 9 evaluated over the entire step.

A priori enclosures over a step with incoming balls $X_0,y_0$ are
$$
 \mathcal Y=y_0+[-H,H],\qquad
 \mathcal X=X_0+[-H,H]\big(4+2\sup|\mu b/d^2|\sup|\mathcal Y|\big).
$$
These follow from $|dy/du|\le1$ and Section 13. Use the interval in $u$ enlarged about its left endpoint by $H$ on both sides when bounding the last coefficient. The equations are smooth there; the a priori enclosures apply along every actual segment.

For clarity the jet coefficients use ordinary powers, with factorials already divided out. Compute the series for $1/b,1/d$ by reciprocal recursion, then multiply to get the coefficients of the functions in the ODE. Write $S=\sin X$, $C=\cos X$. At order $i$ take the right sides of Section 13 by convolution and divide by $i+1$ to get $X_{i+1},y_{i+1}$. Similarly use $S'=CX'$, $C'=-SX'$ for the next sine and cosine coefficients. Each step starts with a fresh enclosure of $\sin X_0,\cos X_0$.

Taylor's theorem for each component now proves the Horner update with the interval remainder, inductively from the input balls. The same rounded code path includes the endpoints of the parameter intervals. There is no numerical tolerance assumption on the true solution.

\newpage

## 17. Coverage, controls and independent audit

On each boundary side of Section 15 fix the indicated signed coordinate. Start the other coordinate at interval $[-1,1]$. Require the signed gap from the target at $u=4$ to exceed $1/250$ on that entire interval. If the comparison is undecided, bisect and require success on both halves. The maximum permitted depth is 9; any unresolved leaf fails the certificate.

For the incoming side reflect the initial angle. There are $14\cdot4\cdot4=224$ combinations of square, side and eccentricity interval. The computation covers them with 2713 accepted subintervals of depth at most 6. The launch endpoints give $y(4)<0.25$ and $y(4)>0.27$, respectively. Subtracting the tail in Section 14 from $1/250$ leaves more than $0.00078$ as required.

**checks.py** verifies the angle ranges, level order and rational margins and tests failure after corrupting an incoming and an outgoing target. For an independent numerical diagnostic **audit.py** integrates instead in true anomaly:
$$
 \frac{d\theta}{df}=\frac{p r^2}{\sqrt{1+e}},\qquad
 \frac{dp}{df}=\frac{0.3\sin(2f-2\theta)}{r\sqrt{1+e}}.
$$
It runs both signs from zero up to $|f|=2\arctan4$ on a grid of 65 points per side plus the launch endpoints. At each of $\eta=0,1/3998,1/1999$ it samples 3642 cases. The smallest observed signed gap exceeds 0.0082, with changes below $2\cdot10^{-9}$ on tightening tolerances.

Only the interval calculation covers the sides between samples. The grid is useful for detecting an incorrect time transformation or reflection.

\newpage

## 18. Matching adjacent passages exactly

A link joins the outgoing side at periapsis $i$ to the incoming side at $i+1$, both targeting the same level $\ell$. Take any integer $m$ such that
$$
 |\ell-m\pi\sqrt2/P|\le0.0004.
$$
Such integers exist since $P>198000$. Use the real lifts starting from the respective chosen periapsis data. Form
$$
 A=\frac{\sqrt2}{P}(\Theta_i^+-\Theta_{i+1}^--m\pi),
 \qquad B=\frac{Y_i^+-Y_{i+1}^-}{2}.
$$
The simultaneous zero of $A+B,A-B$ imposes equality of velocities and congruence of physical angles modulo $\pi$ at the common apoapsis. By torque periodicity, one can translate the second lifted solution by $m\pi$ and concatenate. Uniqueness of ODE solutions makes this an exact orbit.

By Section 14, $A$ differs from $(Y_i^++Y_{i+1}^-)/2-m\pi\sqrt2/P$ by less than $0.0001$. Thus
$$
\begin{aligned}
 |(A+B)-(Y_i^+-\ell)|&<0.0005,\\
 |(A-B)-(Y_{i+1}^--\ell)|&<0.0005.
\end{aligned}
$$
In particular the first residual has strict opposite signs on the two $h_i$ faces and the second on the $g_{i+1}$ faces, independently of all other variables. At a match the common scaled rate is within $0.0005$ of the level.

This is why the two half-passages can be used together. Merely prescribing a new phase before each pulse would not prove anything about the original deterministic equation.

\newpage

## 19. From rest to repeated high spins

Start with the launch interval and take any finite walk of adjacent levels starting at $\ell_0$. Assign one transition square to each edge. For $k$ edges we have $k$ links: one from launch to the first square and one between each pair of successive squares. Fix the unused last outgoing parameter at $+1$. Then exactly $2k$ variables remain, one outgoing and one incoming per link.

Apply the Poincaré–Miranda theorem on this cube to the $2k$ continuous residuals of Section 18. Each has negative and positive signs on its corresponding opposite faces. Equivalently project the point minus the residual vector back to the cube coordinatewise and apply Brouwer's fixed-point theorem; the signs preclude a boundary fixed point. The resulting orbit realizes every match.

With all fourteen edges upwards, the last outgoing rate exceeds $4.04$ by Section 15. Starting at rest it is reached at $s=14.5P$, so
$$
 M_{15}(e)>4.04/\sqrt2>2.02\sqrt{1+e}.
$$
The right side is 2.02 times the periapsis orbital angular velocity. The initial orientation is allowed to depend on $e$.

For any infinite walk starting at $\ell_0$, apply the same construction to successively longer prefixes. Choose an allowed integer per link and keep each choice fixed when extending. All parameters belong to closed intervals. Diagonal subsequence extraction and continuity give every finite set of exact link equations in the limit. The launch still has zero spin.

In particular one can repeatedly climb the entire ladder and descend it. Along such an infinite orbit each matched level is attained to within $0.0005$ in scaled rate; the strict last-face inequality used at the end of the finite construction is not imposed at the turning points.

\newpage

## 20. What a resolution would require

The upper and lower arguments concern different parts of phase space. A single trajectory with an arbitrary number of passages in a bounded rate interval is not by itself evidence of escape from that interval. Similarly the existence of an invariant curve at a high spin does not show that a trajectory from rest approaches it.

For a positive answer it suffices to prove that for every $\epsilon>0$, for **each** sufficiently large $P$ there is some launch from rest reaching an apoapsis rate at least
$$
 \left(\frac{3}{4\sqrt2}-\epsilon\right)\log P.
$$
Neither the launch nor the number of passages has to be uniform. Section 9 gives a necessary time scale: along any sequence approaching the proposed coefficient, $\liminf \log(N+1)/\log P\ge1$. Indeed apply the finite-time bound with fixed $c$ and then let $c$ increase to $2a_*$. Our explicit finite ladder is not long enough to test this scale.

One possible intermediate result would be an unbounded sequence of accessible levels with an eccentricity range depending on the level. The present matching criterion is sufficient, not necessary. In order to extend it to growing spin, the errors in the angular and rate matching have to be small compared with the shrinking width of a transition. A free-passage integral or a fixed absolute error in an impulse model does not control this.

For a negative answer a smaller bound on some sequence of periods would suffice, provided it controls **all** launches and stopping times on that sequence. Evidence for temporary trapping of particular orbits is not enough. Both answers are about the prescribed planar Kepler orbit, with a fixed nonzero triaxiality throughout the limit.

\newpage

## 21. Sources and distinctions

[1] V. V. Makarov and D. Veras, [Chaotic rotation and evolution of asteroids and small planets in high-eccentricity orbits around white dwarfs](https://arxiv.org/abs/1908.04612v1), 2019. Section 2, Eq. (1) gives the continuous equation used here. We fix the orbit and use periapsis units.

[2] V. V. Makarov, A. Goldin and D. Veras, [Gyr-timescale destruction of high-eccentricity asteroids by spin and why 2006 HY51 has been spared](https://arxiv.org/abs/2007.11487v1), 2020. See the apoapsis-to-apoapsis velocity updates and simulation method, especially Figs. 2–5. The numerical treatment reports small increments at high prograde spin.

[3] The same authors, [Spin-orbit resonances of high-eccentricity asteroids: regular, switching, and jumping](https://arxiv.org/abs/2104.11338v1), 2021, Section 2. The model includes a triaxiality parameter of 0.2. Discussions of an apparent lack of an upper cutoff in stochastic or interpolated spin histories are distinct from a proof of unbounded transport from rest for the exact smooth periodic Hamiltonian.

[4] E. Scantamburlo, D. Guzzetti and M. Romano, [On the spin-orbit problem for highly elliptical orbits and recursive excitation](https://arxiv.org/abs/2505.03028v1), 2025. Sections 2.1–2.2 and 3 discuss a Dirac pulse model, its comparison with continuous dynamics and its limitations. An accelerating orbit of the discrete approximation need not cross the barriers of Section 11.

[5] S. Marò, [Relativistic pendulum and invariant curves](https://arxiv.org/abs/1304.8017v1), Section 4, Theorem 2. We use only the invariant-curve criterion as stated there, with the two small remainder functions in its preceding display. The relativistic pendulum is not our spin equation.
