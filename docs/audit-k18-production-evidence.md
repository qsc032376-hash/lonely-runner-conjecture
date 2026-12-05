# Original K18 production evidence acquisition and acceptance criteria

Pinned release k18-v1.0.0, commit ce90a919f375cc6b2a72b9d4efe2ee3a8791472a. Audit date 2026-12-05.

The public Git data directory contains exactly three files: k18_primes.tsv, accel_packages_sha256.tsv, canonical_state_k18.json. No production shard data, executable SBDD4/SBDD2 engine source, or frozen evidence manifest was located in that Git tree. This is a statement about the pinned Git tree, not the contents of the release archives. GitHub release metadata reports the four asset byte counts and SHA256 digests recorded in results/audit-k18-production-evidence-inventory.json. We have not independently hashed any of those release assets. Direct curl failed DNS, browser fetch returned inaccessible, container download failed because the binary URL could not be viewed; Zenodo record API inaccessible. Prior GitHub Actions inventory had no artifacts.

## Required original files
1. k18-ledger-and-certificates-v1.0.0.tar.gz; k18 source/Lean tar.gz; SHA256SUMS.txt.
2. If not inside these archives, frozen evidence manifest with advertised hash c80a1ec6636f87485ec9f31b1b8587ff7b5928e63e4f9ccf9b61cc76848f8af5 and every referenced underlying artifact, particularly complete shard task definitions and cover lists, SBDD4/SBDD2 engine sources or reproducible binaries and options, independent coverage proof or certificates, all lift trees/census gate outputs, and scenario tables for the upper bound.
3. Prior lower-K evidence is a separate dependency.

## Acceptance criteria
- Recompute archive digest and size from actual bytes and compare with pinned release metadata. Inspect archive safely without trusting embedded paths or executable code.
- Check frozen manifest digest, then hash every referenced file; detect missing or duplicated paths. A matching digest alone proves integrity, not correctness.
- For each q, derive required root/orbit universe independently from mathematical definitions. Check the task partition exhausts it (account for overlaps or disjointness). Verify every output cover and its minimality, then independently prove no omitted cover for every shard, for example by complete SAT/UNSAT certificates or exhaustive exact search. Sampling is not sufficient for an independent exhaustive audit.
- Reconstruct lift obligations for each root; independently check every terminal condition and all required children. Only a closed complete gate, with explicitly stated lower-K premises, counts as independently certified.
- Report PASS only when all checks actually succeed; missing artifacts => BLOCKED, resource limit => UNKNOWN. Metadata-only status must never be reported as production certification.

Current verdict BLOCKED_MISSING_ARTIFACT_BYTES. Production shards replayed 0, complete independent K18 prime gates 0/102. No statement that upstream proof is false. No 20-runner research performed.
