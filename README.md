# Spin from rest on very eccentric Kepler orbits

For the prescribed planar spin equation with triaxiality 1/5, take the periapsis distance and gravitational parameter equal to one. Does the supremum of the prograde apoapsis rate from rest at periapsis grow as $3\log(P)/(4\sqrt2)$ as the orbital period $P$ tends to infinity?

**Partial results for review.** [Note (21 pages)](proof.pdf) · [Text](proof.md) · [Work log](log.md). We give a matching upper coefficient as a limsup bound, plus a finite-time logarithmic bound in the number of turns. We also give a computer-assisted construction for $0.999\le e<1$: from rest, more than 2.02 times the periapsis orbital angular speed at the fifteenth apoapsis. Longer trajectories can visit the fifteen specified levels in any prescribed nearest-neighbour walk starting at the lowest. The sharp asymptotics remain open; we do not establish unbounded growth of the supremum with eccentricity.

## Verify the finite ladder

Run here with assertions enabled. Tested on CPython 3.12.3.

```sh
python3 -m pip install python-flint==0.9.0 numpy==2.5.5 scipy==1.18.1
python3 -B cross.py 8
python3 -B checks.py
python3 -B audit.py
```

* [cross.py](cross.py) uses Arb interval Taylor integration on [chain.json](chain.json). The argument is a worker count; fewer workers are fine. It must certify 224 side and eccentricity combinations and both launch endpoints. We obtained 2713 accepted intervals, maximum depth 6. Each signed gap at the cutoff exceeds 1/250. The numbers of subdivisions may depend on interval arithmetic.
* [checks.py](checks.py) checks level order, phase bounds, rational inequalities and two corrupted targets. The tail rate error is below 0.00321 and the one-sided angle-to-rate error below 0.00009.
* [audit.py](audit.py) is a numerical cross-check in true anomaly with a different ODE and normalization. It samples 3642 points at each of three values of the eccentricity parameter and compares two integration tolerances. It is not required for the interval proof.

Section 15 specifies the integer format of the transition squares. The scripts certify the finite inequalities. The passage matching argument in Sections 18–19 and the upper bound in Sections 3–11 require mathematical review. The single-passage linear response is a motivation, not a nonlinear lower bound.

To rebuild with Pandoc, TeX and [layout.tex](layout.tex): `pandoc proof.md -o proof.pdf -H layout.tex --pdf-engine=pdflatex -V geometry:margin=1.15in -V papersize:a4 -V fontsize=12pt -V colorlinks=true -V fontfamily=newtxtext`.

[Development excerpts](development.jsonl) are a selected redacted chronology, not a full transcript: 15 checks (also [separately](trace.jsonl)), 11 public progress messages, five code excerpts and 21 drafting calls whose section texts reproduce the note. Earlier parabolic trials are included for context; use the final elliptic certificate to verify the stated range.

## Roles and licensing

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal Physics Commons proposers, 50% each including supervision and computing resources.

Tools: OpenAI Codex (gpt-6.3-astra xhigh) for literature, derivations, code, tests and writing; Python, python-flint (Arb), NumPy, SciPy, Ruff, Pandoc, TeX Live, Poppler, curl, Git, GitHub CLI, arXiv, Crossref, DataCite and OpenAlex.

Original text and data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Code: [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0). Papers quoted in the excerpts are identified in Section 21.
