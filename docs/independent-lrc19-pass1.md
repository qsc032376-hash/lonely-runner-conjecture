# Independent LRC-19, pass 1 (2026-12-05)

We switch from reproducing Silver's inaccessible production data to independent proofs. We do not assume his LRC(18) claim.

## Bounded theorem
For any 18 distinct positive integers v_i <= 72, some rational t satisfies min_i ||v_i t|| >= 1/19. Common multiples of such sets inherit the conclusion by rescaling time. This is not a proof of the unrestricted conjecture.

For any rational a/d, let E(a,d)={v in [1,B]:19 min(av mod d, -av mod d)<d}. A counterexample must meet every E. We constructed 700 rational-time constraints and proved no hitting set of cardinality <=18. At a node with selected S, excluded F and remaining budget k, choose an edge E disjoint from S; every extension must contain a member of E minus F. Ordered branches partition extensions by the first such member, excluding earlier options in later branches. If E minus F is empty no extension exists. If more than k unhit edges have pairwise disjoint nonempty available parts, no extension exists. These conditions certify each node without relying on generator heuristics. The verifier reconstructs the edge masks from the rational time list. No completeness assertion about the time list is needed, since even a subset of valid constraints suffices.

The certificate generator ran to completion for B=72 (921511 nodes, 299824 branch nodes and 621687 packing leaves). A separate Python checker verified every node and the end marker, and rejected a truncated proof and a forged packing leaf. Certificate gzip SHA-256: a21c0ea3a3e5b7331d75927f92619eb7e7583c39a9a3de6a14c7ccd74b0bfd7a. The complete generator, verifier, and compressed certificate are supplied separately in the chat ZIP; the binary is not committed in this pass. No Lean proof of the verifier yet.

Exploratory searches for B=76,80,84 reached their four-second budgets and returned UNKNOWN, not a counterexample. See results/independent-lrc19-b72.json. The finite theorem is independent of smaller LRC and the original production evidence. Full proof remains open in this project. The major obstacle is an adequate global reduction and independently provable divisibility gates, not just increasing B. Future finite experiments should target that reduction.
