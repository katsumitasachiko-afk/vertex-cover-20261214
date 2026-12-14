# Minimum Vertex Cover research — 2026-12-14

## 1. Requirements and qualification gate

Return the exact minimum vertex cover size for every graph, in order. T is 1–64; N is 1–40. Undirected duplicate edges, including reversed duplicates, must be deduplicated; M counts input lines, not distinct edges, and can reach 1,560. Isolated vertices contribute zero. Read /input/<id>.in and write /output/<id>.out, one plain integer per line. Grading closes stdin and ignores stdout. The implementation will also support MAKEFUN_INPUT_DIR and MAKEFUN_OUTPUT_DIR and a local stdin fallback when no input files exist.

Runtime is Python 3.13, `python3 -P -s main.py`, standard library only, no network or installation. Each hidden test and practice test has a 1.9 s whole-process wall cap; other public examples have 1 s. Repository contents must total at most 1 MiB. Two executions must produce identical bytes. These are correctness and admission gates, not optional optimizations.

## 2. Rank and field research

Source: the coordinator's 2026-12-14 09:00 WIB API snapshot, local brief.txt, competition.json, requirements.json and leaderboard.json. There are 112 rival entries. Rival implementation contents and competitive CPU scores are BLIND: the leaderboard withholds sources and metrics, so titles cannot establish implementation quality or rank. The visible public pass data is not evidence of hidden-test performance.

Title saturation: cover 65, vertex 51, kernel 48, exact 44, clique 32, minimum 27, complement 27, bound 23, branch 21, bitmask 18, max 10, leaf 10, matching 7, MCQ 7, Tomita 7, colouring 6, bipartite 5. The inferred competitive pattern is complement maximum clique with Tomita/MCQ colouring bounds plus isolated/leaf/component reductions and a König bipartite path. This is a hypothesis from titles and the rules, not inspected rival code.

The rules report M4 CPU maxima per hidden batch around 0.04 s for clique-cover or complement-colouring bitmask searches and 0.08 s for maximum-degree cover branching with matching bounds, versus 0.30 s for sets. Lowest-numbered-vertex branching and uncovered-edge branching exceed caps. Grader slowdown was about 4.2× for the reference; local timings are comparative evidence only.

## 3. Rules and test distribution

Fastest exact qualifying entry wins; every hidden case must pass. CPU is the trimmed mean of five fresh-container timed runs after one untimed run, net of the null-entry control. A later entry overtakes an earlier one only at 95% one-sided confidence. Force_Last applies: the latest entry counts. Free entry; at most five submissions per UTC day. Deadline: 2026-12-18 01:00 UTC. There are nine heat contenders, three paid places, and a one-round playoff. No submission is authorized in this build session.

The ten hidden families are bipartite/forests; dense; format/small (including duplicates); medium density; mixed; planted/reducible; random regular degrees 3–13; sparse; symmetric (circulants, Petersen, Kneser, Paley); and traps (odd cycles, Mycielski, greedy traps, unions). There are 614 graphs, 347 with 40 vertices. Labels f01–f10 and vertex/edge orders are randomized; no label or order shortcuts are legitimate. Public examples are sample, 64 edge cases, and 38 regular practice graphs, separate from hidden data.

## 4. Make Fun judging

Metric judging, not a pairwise prose judge. Criterion 1: write every exact answer through the required file interface within limits. Criterion 2: among entries passing all hidden cases, minimize measured CPU net of the null control. Determinism, source provenance, repository size and sandbox restrictions remain gates. The README's claims and differentiating title do not substitute for correctness or measured speed.

## 5. Candidate comparison and selected design

| Candidate | Exactness / speed case | Technical and editorial risk |
| --- | --- | --- |
| Complement maximum clique, Tomita MCQ | MVC = N − maximum independent set = N − clique number of complement. Greedy proper colouring bounds every search prefix; strong on dense and medium input. | Incorrect prefix bounds or pruning equality in the wrong place breaks exactness. Sparse originals give dense complements and larger search. Highly saturated title cluster; no novelty claim warranted. |
| Vertex-cover branch and reduce | Branch on taking a maximum-degree vertex or all its neighbours, with maximal-matching lower bound. Leaf reduction and components help sparse/reducible cases. | Matching must be a lower bound, never returned as the cover on arbitrary graphs. Repeated degree scans/matching bounds can dominate at N=40; no claim of better speed without measurement. |
| Direct MIS maximum-degree branching | Include a vertex and remove its closed neighbourhood, or exclude it. Safe isolated/leaf reductions and clique-cover upper bound. | Greedy independent set alone is only a lower bound. Degree-two inclusion is unsafe. Exponential symmetric cases and per-node reductions can cost more than MCQ. |

Selected hybrid to implement and benchmark: deduplicated bitmasks; strip isolated vertices and leaf/neighbour pairs; split remaining components; test bipartiteness and use exact augmenting-path maximum matching; use complement MCQ colouring on general components. Compare the general kernel with direct MIS and maximum-degree cover branching on seeded synthetic families before finalizing. Only retain complexity that measurements justify.

Three-word angle: **Measured Reduction Dispatch**. It is less title-saturated than “complement clique kernel”, but is an engineering emphasis, not a novel algorithm or a predicted winning rank. Correctness risks shared by every candidate: reversed duplicates, dropping vertices 32–39, counting isolated vertices, solving only the largest component, assuming bipartiteness without checking all edges, and confusing MIS size with MVC size. Recursion depth is bounded by at most 40 active vertices (matching also at most 40), comfortably below Python's default. Bound masks explicitly when constructing complements to avoid unbounded Python negative integers.

Implementation evidence: the first full run checked 304 random graphs (N≤18) against every subset, 205 structured graphs, and 100 bipartite graphs against a separate list-based matcher. All three candidate kernels agreed on six synthetic families. Initial median CPU for 64 regular degree-6–10 graphs: hybrid MCQ 0.071271 s, direct MIS 0.261383 s, VC/matching 0.225902 s. For 64 dense/medium graphs: 0.028201 s, 0.058054 s, 0.055125 s respectively. The hybrid solved the 305 structured/bipartite cases in 0.012477 s versus pure MCQ's 0.069693 s, justifying the reductions/matching path.

A second experiment preserved original labels and formed each complement row in one bit operation. Regular degree-6–10 improved from 0.071731 to 0.054563 s and dense/medium from 0.028287 to 0.018210 s; sparse regressed from 0.028885 to 0.037428 s. Final design therefore uses original labels for cores with average degree ≥6 and degree-ordered relabelling for sparser cores. This affects search order only, never exactness. All 28 tested circulants and Paley graphs of orders 5, 13, 17, 29, 37 agreed with separate direct-MIS search. The threshold is an empirical choice, not a claim of optimality. Local environment is Linux x86_64, Python 3.12.3; Python 3.13 is unavailable here. Times exclude process startup unless explicitly labelled wall time; neither hidden performance nor a competitive rank is known.
