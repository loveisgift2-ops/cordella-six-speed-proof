# The value whose denominator is tested

Let $W$ be six distinct positive integers. Write $\lVert x\rVert=\min_{n\in\mathbb Z}|x-n|$ and let $t$ range over $\mathbb R/\mathbb Z$. At a common time $t$, set $f_W(t)=\min_{w\in W}\lVert wt\rVert$ and $M(W)=\max_t f_W(t)$. The continuous piecewise-linear function attains its maximum, and its rational breakpoints and intersections give a rational optimal value.

The main preprint claims that if $M(W)<1/6$ and $M(W)=p/q$ in lowest terms with $q>0$, then $q$ is odd. Equality at $1/6$ falls outside this implication. For example, the stored certificate for $(1,3,4,5,18,46)$ gives a maximum of $4/25$ at $t=23/50$. The denominator tested here is 25.

If $g=\gcd(W)$, multiplication by $g$ maps the time circle onto itself. Thus the value for $W/g$ equals that for $W$, and a normalized witness at $t$ gives an original witness at $t/g$. The sum bounds in the proof use the **primitive** speeds.

[Main paper, Introduction and scope](../papers/MAIN_PROOF.pdf) · [Exact certificates](../verification/twelve_values.json)
