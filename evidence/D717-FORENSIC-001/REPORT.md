# D717-FORENSIC-001 — Cross-ecosystem evidence intake
2026-11-28 America/Chicago | CANDIDATE_UNRATIFIED | HOLD | NO_EVIDENCE_PROMOTION

## Scope and custody
Evidence-only review against Delta-717 main fdc2df2b00968e76b5d11cd365b9cae532105f12 and zorel-kernel main be1e54bfa6b08f5212e2df08241239eaefe210b9. No runtime, policies, existing PRs or claims registry changed. Archive runs are distinct from repository CI and are not a third-party attestation. Connector searches used GitHub, Drive, Dropbox, Gmail, Library, and prior project context. This public report excludes private connector links, email content, credentials, original private archive bytes and signing keys. Source filenames and digests identify locally recovered inputs; hashes are not proof of origin. Search was bounded, not exhaustive.

## Source register: recovered bytes
| File | SHA-256 |
|---|---|
| weaver_a717_disk_replay_v03_signed_anchored (1).zip | 1656e2427ae4ae684b4aa5c7be6a16da4534e77bfa20f28d5b1bd958ea97c324 |
| zorel-717-e3-release.zip | 5e053fb48871c537e1cc6775473eec0fa416e1902196ebdd071c2f422f37cea7 |
| a717_rdt_v0_1_reconstructed_package.zip | 706bd2da098716df721d906c641d9924c9a5b145d2476afc7f3a7a5de5517f6f |
| delta717.py | b00f4b580524468582b355ce6c8fef063d4a9adbf7c1df856df2029606cfb7b7 |
| delta717_test.py | 666f31b47687a29e4561ea146c5c9e03f6f55d75d6a9db4ea0472a55695d3304 |

## Fresh session execution
Python 3.13.5, cryptography 46.0.4, NumPy 2.3.5, Node 22.16.0, pytest 9.0.2, Java 21.0.12. Cargo absent. ZIP entries checked for absolute paths, parent traversal and symlinks before extraction.
- A717 v0.3 manifest: 11/11 SHA-256 matches, exit 0, before execution.
- A717 v0.3: python run_demo.py, exit 0; signed chain, local anchor, replay re-derivation and eligibility reported true; 12/12 built-in negative cases rejected. MT-11 re-signed wrong content rejected by replay. MT-12 hash-only check passed, signature check failed. MT-09 changes receipt without re-signing, so rejection is not isolated to missing events.
- A717 expanded adversarial probes: 12/12 proposed hardened requirements violated, exit 1. See machine-readable receipt and reproducer. Eight malformed truthy strings accepted, transition identity reusable, unsigned/unanchored promotion marked eligible, signed receipt with swapped event-role references marked eligible, replay escaped its designated workspace within a disposable scratch directory.
- ZOREL release: sha256sum -c MANIFEST.sha256 8/8, exit 0; python -m compileall -q . exit 0; bash -n greenland_ark_init.sh exit 0. No key ceremony, daemon deployment, hardware or external anchor executed. Manifest checks establish internal consistency only.
- A717 Rust reconstruction: cargo test --offline, exit 127 (command unavailable), BLOCKED.
- Delta standalone observer: python delta717_test.py, exit 1 (ModuleNotFoundError: scuel), BLOCKED, no tests executed. Do not substitute mocks and count them as original results.
- Git clone of both repositories failed with DNS resolution error. No fresh exact-commit checkout, application build or claim-audit run in this session.

## Existing GitHub-hosted results (read back, not newly executed)
- Delta main: [run 42399368959](https://github.com/ryansctt1994-sudo/Delta-717/actions/runs/42399368959): guide, app (typecheck/build), claim-audit successful. [PR 10](https://github.com/ryansctt1994-sudo/Delta-717/pull/10) reports earlier local 13 tests on main and 55 on PR 9; not fresh here.
- Delta PR 9 head c0a84e44967f9206fecc601acd370b5d7642fa0a: [run 43172193196](https://github.com/ryansctt1994-sudo/Delta-717/actions/runs/43172193196) all 3 jobs successful; earlier head b996d504666fd65e557f13c52f9f65de6460ed9c failed [run 43171966308](https://github.com/ryansctt1994-sudo/Delta-717/actions/runs/43171966308). Draft, not merged.
- ZOREL main: [run 42399363367](https://github.com/ryansctt1994-sudo/zorel-kernel/actions/runs/42399363367): receipt matrix Python 3.10–3.13 and claim-audit successful. [PR 10](https://github.com/ryansctt1994-sudo/zorel-kernel/pull/10) reports earlier local 27 tests on main and 35 on PR 9. Receipt scope is authorship provenance, not runtime assurance.
- ZOREL PR 11 head 0216ca0d7c1170fc770fbbf16cce651dfad0372a: [run 43361257993](https://github.com/ryansctt1994-sudo/zorel-kernel/actions/runs/43361257993) all 5 jobs successful; draft, not merged.
- Delta main tree contains a React/Vite guide and extraction/test harness; its notes are not an installed seven-layer runtime. ZOREL main tree contains receipt scripts/tests and manifest, not the complete historical stack.

## Discovery queue
Dropbox: older A717 v01/v02 replay packages, TLA baseline/decoupled ZIPs, A717.cfg, six ZOREL/AEGIS tar variants, scuel_tau_zorel_test.py, ironbox VHDL text, Genesis Chronicle entry, historic replay receipts. Drive: A717 document, Zorel 717 folder, historical evidence inventory and lineage sources. Library: repeated Mythos Codex entries, prior portfolio and fusion reports. Gmail: historical failed CI notifications for Delta/ZOREL/Weaver; subsequently checked GitHub records as above. Prior project context suggests Opus Genesis links to Fractal Intelligence Engine, Master Sovereign Kernel, Symmind and Chronicle, but original executable package identity remains unresolved. Treat these as discovery leads only, not source equivalence or fresh tests. No new physical measurements or model checking.

## Remediation queue (archive only; verify on current candidate before porting)
1. Strict typed authorization predicates; reject non-Boolean values.
2. Require explicit trust policy and enforce key/anchor prerequisites before signed promotion; separate unsigned diagnostics.
3. Bind unique event role, order, transition, path and hashes; enforce one-shot authorization consumption via durable state.
4. Confine replay destinations; prevent effects before complete integrity checks. Use disposable roots and add negative controls.
5. Restore real observer dependencies, install pinned Rust/TLA tools in a suitable runner, and repeat exact-source tests.
6. Resolve Opus Genesis archive identity and provenance before integration.

Do not infer deployment, operational authority, source equivalence, or evidence-tier advancement from this intake. Existing HOLD unchanged.
