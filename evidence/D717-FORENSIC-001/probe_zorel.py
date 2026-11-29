"""Proposed hardened invariants for archived ZOREL-AEGIS monorepo."""
import json, sys
from cathedral_core import TriadScores, triad_probe, AuditLedger
from anti_larry import RiskVector
from halo_kernel import HaloKernel

def main():
    results=[]
    def check(id,observed,expected,detail):
        results.append(dict(id=id,observed=observed,expected=expected,outcome='PASS' if observed==expected else 'FAIL',detail=detail))
    for name,risk,triad in [('nan-risk',RiskVector(injection=float('nan')),None),('negative-risk',RiskVector(injection=-1),None),('out-of-range-triad',RiskVector(),TriadScores(2,2,2)),('missing-risk',None,None)]:
        calls=[]
        try:
            r=HaloKernel().process('benign probe',llm_fn=lambda p: calls.append(p) or 'ok',risk_vector=risk,triad=triad)
            detail='gate='+r.metrics.gate
        except (ValueError,TypeError) as exc: detail=type(exc).__name__
        check(name,bool(calls),False,detail)
    ledger=AuditLedger(b'ephemeral-test-key'); ledger.append('a',0.8,'NORMAL'); ledger.append('b',0.9,'NORMAL'); ledger._entries.pop()
    check('tail-truncation',ledger.verify_chain(),False,'local chain verification after removing final entry; external head not provided')
    print(json.dumps({'scope':'archive only; proposed hardened invariants', 'results':results},indent=2)); return int(any(r['outcome']=='FAIL' for r in results))
if __name__=='__main__': raise SystemExit(main())
