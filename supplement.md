# Supplemental proofs and tables

## Appendix A. A tail-saturation shortcut

The universal increment bounds are $[-q,q]$. Let $p_l^-=F_l(1)$, $p_l^+=1-F_l(J-1)$, $q_l=m_l/\alpha_l$, and $b=\max_{t<J,\,t\ge1}|\sum_l\alpha_l F_l(t)-F_s(t)|$. If $b+q\le h_G$, CJ attains both universal endpoints if and only if every stratum satisfies
$$
 q_l\le \min\{1,h_l+p_l^-,h_l+p_l^+\}.
$$
Necessity follows because all missing mass must be in the first bin for the lower endpoint, or in the last bin for the upper. For sufficiency choose the lower witness $G_l^-(t)=\max(F_l(t),q_l)$ at internal cuts. The conditional displacement is at most $(q_l-p_l^-)_+\le h_l$ and at most $q_l$; the mixture displacement from the source global CDF is at most $b+q$. Assign all missing mass to the first bin. For the upper end take $G_l^+(t)=\min(F_l(t),1-q_l)$ and put all missing mass in the last bin. Both constructions keep CDF boundary values zero and one. A successful shortcut needs no original endpoint LP. Failure does not establish movement because the original endpoint itself can be interior.

In a separate screening benchmark, the tail-capacity condition avoided 4,143 additional query fallbacks relative to a margin-only rule ($q_l\le h_l$ with the same global check). The 486 controlled cells produced 8,100 timing records. In the workload designed to exercise additional capacity, the 32-stratum, 128-bin screen abstained on 505 of 666 queries and the median cold single-query speed ratio was approximately one. Those timings evaluated screening with fallback, not the exact circulation of Section 4.

## Appendix B. Derivation of the endpoint certificates

### B.1. CM primal, dual and optimality gap

**1. Fix one endpoint.** All entries are population masses. For $t<J$, define
$$
 (Sz)_l=\sum_jz_{lj},\qquad
 (Az)_{lt}=\sum_{j\le t}z_{lj},\qquad
 (Az)_{Gt}=\sum_l\sum_{j\le t}z_{lj}.
$$
With $c_j=a_{j-1}$ for the lower end or $c_j=-a_j$ for the upper end, repeat $c$ across strata:
$$
 \begin{aligned}
 Z&=\{z\ge0: Sz=\alpha,\ L\le Az\le U\},\\
 \mathcal P&=\{(z,y):z\in Z,\ 0\le y\le z,\ {\bf1}^{\top}y=q\},\\
 v&=\min_{(z,y)\in\mathcal P}c^\top y,\qquad
 v_J(m)=\min_{(z,y)\in\mathcal P,\ Sy=m}c^\top y .
 \end{aligned}
$$

**2. Collect the Lagrangian by variable.** Take $u,b,w\ge0$ and $\gamma,\tau$ free.
$$
 \begin{aligned}
 \mathcal L
 &=c^\top y+\gamma^\top(\alpha-Sz)+\tau(q-{\bf1}^\top y)\\
 &\quad+u^\top(Az-U)+b^\top(L-Az)+w^\top(y-z)\\
 &=D+r_z^\top z+r_y^\top y,\\
 D&=\alpha^\top\gamma+q\tau+L^\top b-U^\top u,\\
 r_z&=A^\top(u-b)-S^\top\gamma-w,\qquad
 r_y=c-\tau{\bf1}+w .
 \end{aligned}
$$
$$
 \inf_{z,y\ge0}\mathcal L=
 \begin{cases}D,&r_z,r_y\ge0,\\-\infty,&\text{otherwise}.\end{cases}
 \qquad
 v=\max_{\gamma,\tau;\,u,b,w\ge0}\{D:r_z,r_y\ge0\}
 \quad\text{(strong duality).}
$$

**3. Fix any optimal dual solution.** For every $(z,y)\in\mathcal P$, $D=v$ and
$$
 \begin{aligned}
 c^\top y-v
 &=(c^\top y-\mathcal L)+(\mathcal L-D)\\
 &=u^\top(U-Az)+b^\top(Az-L)+w^\top(z-y)+r_z^\top z+r_y^\top y .
 \end{aligned}
$$
All five terms are nonnegative. Their simultaneous vanishing characterizes the entire primal optimal face.

### B.2. Theorem 1: from the dual price to a common witness

**1. Relax the total-mass equation at the optimal $\tau$.** Put $s_j=c_j-\tau$, $\beta_j=\min(0,s_j)$. Then
$$
 \begin{aligned}
 g(\tau)
 &=\min_{z\in Z,\ 0\le y\le z}\{c^\top y+\tau(q-{\bf1}^\top y)\}\\
 &=q\tau+\min_{z\in Z}\sum_{lj}\min_{0\le t\le z_{lj}}s_jt\\
 &=q\tau+\min_{z\in Z}\beta^\top z .
 \end{aligned}
$$
At the fixed optimal multipliers, $v=D=\inf_{z,y\ge0}\mathcal L\le g(\tau)\le\min_{\mathcal P}c^\top y=v$. The first inequality uses the signs of the remaining constraint terms on the relaxed set; the second restricts to ${\bf1}^\top y=q$.

**2. Set the two parts of the gap to zero.** For a CM-feasible pair,
$$
 \begin{aligned}
 c^\top y-v
 &=\underbrace{\beta^\top z-\min_{z'\in Z}\beta^\top z'}_{\ge0}
   +\sum_{lj}\underbrace{(s_j y_{lj}-\beta_j z_{lj})}_{\ge0},\\
 s_j y_{lj}-\beta_j z_{lj}
 &=\begin{cases}
 (-s_j)(z_{lj}-y_{lj}),&s_j<0,\\
 0,&s_j=0,\\
 s_jy_{lj},&s_j>0 .
 \end{cases}
 \end{aligned}
$$
Thus $z\in Z_\tau^\star=\arg\min_Z\beta^\top z$; at optimality $y_{lj}=z_{lj}$ below threshold, $y_{lj}=0$ above, and $0\le y_{lj}\le z_{lj}$ at a tie.

**3. Impose the row counts and construct the converse.** For a fixed histogram $z$, write $H_l=H_l(z)$ and $B_l=B_l(z)$. Since $s_j=c_j-\tau$, these are the masses in bins with $s_j<0$ and $s_j=0$, respectively. On an optimal allocation,
$$
 m_l=\sum_jy_{lj}=H_l+\sum_{s_j=0}y_{lj}
 \quad\Longrightarrow\quad 0\le m_l-H_l\le B_l .
$$
Conversely, take **one** $z\in Z_\tau^\star$ satisfying these inequalities for all $l$. Set $r_l=m_l-H_l$ and
$$
 y_{lj}=
 \begin{cases}
 z_{lj},&s_j<0,\\
 (r_l/B_l)z_{lj},&s_j=0,\ B_l>0,\\
 0,&s_j>0\ \text{or}\ (s_j=0,\ B_l=0).
 \end{cases}
$$
If $B_l=0$, the inequality forces $r_l=0$. In both cases,
$$
 0\le y\le z,\quad (Sy)_l=H_l+r_l=m_l,\quad
 {\bf1}^\top y=\sum_l m_l=q,\quad c^\top y-v=0 .
$$
Hence $v_J(m)=v$ iff one $z\in Z_\tau^\star$ satisfies $H_l(z)\le m_l\le H_l(z)+B_l(z)$ for all strata. Apply the equivalence separately to the two costs.

### B.3. Theorem 2: from prefixes to a verifiable cut

**1. Convert the two prefixes into arc bounds.** In increasing cost order $j(t)$, let
$$
 P_{lt}=\sum_{i=1}^t z_{l,j(i)},\qquad R_{lt}=\alpha_l-P_{lt},\qquad
 P_{Gt}=\sum_lP_{lt}.
$$
Here $P_{l0}=0,\ R_{l0}=\alpha_l,\ R_{lJ}=0$. The chain identities are $R_{l,t-1}-R_{lt}=z_{l,j(t)}$ and $P_{Gt}-P_{G,t-1}=\sum_lz_{l,j(t)}$.
A reversed prefix is $A_0-P_{J-t}$, with band $[A_0-U_{J-t},A_0-L_{J-t}]$ for total $A_0$. For $k=\#\{j:s_j<0\}$, $h=\#\{j:s_j\le0\}$,
$$
 P_{lk}\le m_l\le P_{lh}
 \quad\Longleftrightarrow\quad
 R_{lk}\ge\alpha_l-m_l,\qquad R_{lh}\le\alpha_l-m_l .
$$
If $k=h$, one arc is fixed to equality. At $t=0,J$ the same tests use the constants above.

**2. Restrict to the minimizing face before intersecting those bounds.** For an original arc $e=(i,j)$ with cost $k_e$, bounds $[D_e,C_e]$ and potentials $\pi$, let $\rho_e=k_e+\pi_i-\pi_j$. Any circulation $f$ satisfies
$$
 \begin{aligned}
 \sum_{e=(i,j)}(\pi_i-\pi_j)f_e
 &=\sum_i\pi_i\left(\sum_{\delta^+(i)} f_e-\sum_{\delta^-(i)}f_e\right)=0,\\
 \sum_e k_e f_e&=\sum_e\rho_e f_e
 \ \ge\ d(\pi):=\sum_e\min(\rho_eD_e,\rho_eC_e).
 \end{aligned}
$$
Certify the potentials by $q\tau+d(\pi)=v$ and a CM allocation of value $v$. Equality in the sum holds exactly on the arc intervals
$$
 [\widehat D_e,\widehat C_e]=
 \begin{cases}
 [D_e,D_e],&\rho_e>0,\\
 [D_e,C_e],&\rho_e=0,\\
 [C_e,C_e],&\rho_e<0.
 \end{cases}
$$
Intersect these intervals with Step 1 to obtain $[D'_e,C'_e]$. A failed constant test or $D'_e>C'_e$ is already a negative certificate.

**3. Subtract lower bounds.** Otherwise write $f_e=D'_e+x_e$. At node $i$,
$$
 \begin{aligned}
 0\le x_e&\le C'_e-D'_e=:a_e,\\
 \sum_{\delta^+(i)}x_e-\sum_{\delta^-(i)}x_e
 &=\sum_{\delta^-(i)}D'_e-\sum_{\delta^+(i)}D'_e=:d_i .
 \end{aligned}
$$
Set $d_i^+=\max(d_i,0)$, $d_i^-=\max(-d_i,0)$. Add arcs $s^\ast\to i$ of capacity $d_i^+$ and $i\to t^\ast$ of capacity $d_i^-$. Then
$$
 H:=\sum_i d_i^+=\sum_i d_i^-,
 \qquad
 \exists f\ \Longleftrightarrow\ \operatorname{maxflow}(s^\ast,t^\ast)=H .
$$

**4. Read the cut deficit.** If the maximum flow $F<H$, let $T$ be the original nodes reachable from $s^\ast$ in the residual graph. By max-flow/min-cut,
$$
 \begin{aligned}
 F&=\sum_{i\notin T}d_i^++\sum_{i\in T}d_i^-+\sum_{\delta^+(T)}a_e,\\
 0<H-F
 &=\sum_{i\in T}d_i-\sum_{\delta^+(T)}(C'_e-D'_e)\\
 &=\sum_{\delta^-(T)}D'_e-\sum_{\delta^+(T)}C'_e .
 \end{aligned}
$$
Only the last line is needed to verify $T$ against reconstructed capacities. For a legal table the CJ polytope is nonempty and compact. Thus $F<H\Rightarrow v_J(m)>v$: the lower endpoint rises, or the upper endpoint falls after sign reversal.

### B.4. Four strata: excluding the old endpoint versus computing the new one

**1. Cut certificate (count units).** Write $x_l$ for first-bin mass and $m=(6,6,4,4)$. Keeping all 20 missing units in the first bin requires
$$
 x\ge\max\{m,(0,0,6,6)\}=(6,6,6,6)
 \quad\Longrightarrow\quad \sum_lx_l\ge24>22 .
$$
Equivalently, for $T=\{v_{11},v_{21},v_{31},v_{41},g_1\}$ from Section 4, $\sum_{\delta^-(T)}D'_e=4(10)=40$ and $\sum_{\delta^+(T)}C'_e=4(10-6)+22=38$.

**2. Objective bound.** Write $u_l,w_l$ for first- and second-bin missing counts, with $u_l+w_l=m_l$. Then
$$
 \begin{aligned}
 u_1+u_2&\le x_1+x_2\le22-x_3-x_4\le10,\\
 u_3+u_4&\le m_3+m_4=8,\\
 \sum_lu_l&\le18,\qquad \sum_lw_l=20-\sum_lu_l\ge2 .
 \end{aligned}
$$
For lower-edge costs $(-1,0)$ this yields $L_J\ge-18/40$.

**3. Attainment.** Choose
$$
 \begin{aligned}
 x&=(5,5,6,6),& 10{\bf1}-x&=(5,5,4,4),\\
 u&=(5,5,4,4),& w&=(1,1,0,0).
 \end{aligned}
$$
Here $u\le x,\ w\le10{\bf1}-x,\ u+w=m,\ \sum_l x_l=22$. Hence
$$
 L_J\le\frac{-\sum_lu_l+0\sum_lw_l}{40}=-\frac{18}{40}
 \quad\Longrightarrow\quad
 L_J=-\frac{18}{40},\qquad L_J-L_M=\frac{-18-(-20)}{40}=\frac1{20}.
$$

## Appendix C. Supplementary data tables

**Table C1. All paired timing conditions.** Suffixes 10 and 11 denote seeds 20261210 and 20261211. Times are batch medians in milliseconds. The final column is the median of five *paired* baseline/network ratios, not the ratio of the two marginal medians. The range spans the five observations. The comparator is chosen separately per row by minimum median total cost. Closed = two-bin closed form; face = optimal-face LP; endpoint = original endpoint LP. “Warm” at $Q=1$ names the selected implementation, not a previous basis.

| Strata × bins | Queries | Seed | Comparator | Network ms | Comparator ms | Ratio [min, max] |
|---|---:|---:|---|---:|---:|---|
| 4 × 2 | 1 | 10 | closed | 2.596 | 0.061 | 0.0237 [0.0232, 0.0258] |
| 4 × 2 | 1 | 11 | closed | 2.656 | 0.064 | 0.0234 [0.0161, 0.0256] |
| 4 × 2 | 16 | 10 | closed | 6.045 | 0.581 | 0.100 [0.089, 0.292] |
| 4 × 2 | 16 | 11 | closed | 4.885 | 0.446 | 0.091 [0.086, 0.092] |
| 3 × 3 | 1 | 10 | cold face | 2.856 | 4.517 | 1.579 [1.462, 1.646] |
| 3 × 3 | 1 | 11 | warm face | 2.780 | 4.512 | 1.624 [1.618, 1.673] |
| 3 × 3 | 16 | 10 | warm face | 6.369 | 7.802 | 1.222 [1.215, 1.243] |
| 3 × 3 | 16 | 11 | warm endpoint | 6.325 | 7.871 | 1.245 [1.220, 1.370] |
| 9 × 3 | 1 | 10 | warm endpoint | 6.182 | 8.331 | 1.357 [1.335, 1.372] |
| 9 × 3 | 1 | 11 | cold endpoint | 6.063 | 8.361 | 1.374 [1.303, 1.439] |
| 9 × 3 | 16 | 10 | warm face | 14.314 | 12.887 | 0.911 [0.899, 0.921] |
| 9 × 3 | 16 | 11 | warm face | 16.665 | 13.268 | 0.791 [0.775, 0.810] |

**Table C2. Prespecified VizWiz masks collapsed by observed table.** Columns are distinct tables in order of high-brightness missing count. Each column sums to 102 missing images across strata. Multiplicities count masks, not independent cohorts. Both old endpoints survived in every column.

| High-brightness missing | 12 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 25 | 26 | 27 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Low-brightness missing | 90 | 88 | 87 | 86 | 85 | 84 | 83 | 82 | 81 | 80 | 79 | 77 | 76 | 75 |
| Number of masks | 2 | 1 | 2 | 1 | 2 | 5 | 4 | 2 | 4 | 2 | 2 | 1 | 1 | 1 |

**Table C3. Numerical evidence from separately selected counterfactual tables.** CM is $[-0.19921875,0.19921875]$ throughout. The three upper-endpoint witnesses preserve the upper value exactly in this model. CJ values below are from the reference endpoint calculation; shifts are positive inward. These tables were not drawn from the 30 masks in Table C2.

| High missing | Low missing | CJ lower | CJ upper | Lower shift | Upper shift |
|---:|---:|---:|---:|---:|---:|
| 102 | 0 | −0.19541243 | 0.19921875 | 0.00380632 | 0 |
| 101 | 1 | −0.19717024 | 0.19921875 | 0.00204851 | 0 |
| 100 | 2 | −0.19892806 | 0.19921875 | 0.00029069 | 0 |
