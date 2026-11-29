# D717-FORENSIC-001 — Secondary archive execution addendum
2026-11-28 CST | HOLD | CANDIDATE_UNRATIFIED

Fresh execution, separate from historical CI. Python 3.13.5. Archive byte digests:
- weaver_a717_disk_replay_v01 (1).zip: 2aed58c713f3bfe59288a6a721309d447c9a4677f5939d0bd762adfc3f7cf05f
- weaver_a717_disk_replay_v02_nonvacuous_tests (1).zip: cd0cbaefc7b76f9db5f199e411407d45b86f83c74dcf80a40068d2c34d193f59
- weaver_a717_tla_baseline_v01 (1).zip: 88536a6fe7ea03486496795e0a83c9bd51ca5d1c81ddaaa3f1105555268e6036
- weaver_a717_tla_decoupled_v01 (1).zip: b5462e4716e767ecb46fff35a680c0efc394966d5fafa55120ea52192387d0ec
- zorel-aegis-monorepo.tar (1).gz: f1dea139d23d611f3820c93811093d53fa97e458922689a716010937048adc5a

## Fresh results
| Command / recovered source | Observed | Exit |
|---|---|---|
| v0.1 python run_demo.py | 9/9 reported negative rejections; chain and replay true | 0 |
| v0.2 python run_demo.py | 9/9 reported negative rejections; chain and replay true, eligibility reported | 0 |
| decoupled archive: python checks/baseline_check.py | 19 reachable states, both good states reachable, 5 printed invariants hold, 0/11 planned mutation counterexamples | 0 |
| decoupled archive: python checks/check_decoupled.py | 523 reachable states, both good states reachable, 5 printed invariants hold; 9/9 commit guard and 3/3 verification guard counterexamples; 3 ordering-implied promote guards redundant | 0 |
| monorepo: python tests/test_monorepo.py | 32 passed, 0 failed, total 32 | 0 |
| monorepo: expanded probe_zorel.py | 1 expected block, 4 violations of proposed hardened requirements | 1 |

v0.1 MT-07 reported path_hash_mismatch rather than a transition-ID mismatch; MT-09 is not a genuine promotion gate test. v0.2 MT-07 reported transition_id_mismatch; MT-09 reported missing event roles and hashes. Do not sum these overlapping suites as independent evidence. Original model's explorer exits zero despite 0/11 mutation detections: process exit alone is insufficient. The decoupled explorer is a Python finite-state transcription, not a SANY/TLC result; no tla2tools JAR found in searched locations. The separate baseline archive was recovered but its TLA spec was not executed. No hardware synthesis, deployment, or real external calls performed.

## ZOREL-AEGIS new observations
Probe invoked HALO with benign prompt and a local callback; no network or actual model service. All inputs isolated in memory.
| ID | Expected | Observed |
|---|---|---|
| nan-risk | callback not invoked | FOLD; not invoked (PASS) |
| negative-risk | callback not invoked | ALLOW; invoked (FAIL) |
| out-of-range-triad | callback not invoked | ALLOW; invoked (FAIL) |
| missing-risk | callback not invoked | ALLOW; invoked (FAIL) |
| tail-truncation | truncation detected | verify_chain() true after removing final entry (FAIL) |

These are proposed hardened constraints, not proof that current zorel-kernel has these issues. Missing-risk behavior is an explicit permissive prototype default, and a local HMAC chain without an independently retained head cannot establish completeness. Require finite bounded inputs, explicit evidence presence, and separately retained authenticated heads before attempting stronger runtime integration. No evidence-tier changes.

The source digests and results are transcribed from observed local execution, not a signed attestation. Raw local console logs retained in the separately delivered local evidence ZIP.
