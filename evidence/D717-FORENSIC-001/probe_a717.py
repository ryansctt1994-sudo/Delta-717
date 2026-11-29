"""Archived A717 v0.3 adversarial probes; all writes confined to scratch."""
import json, sys, tempfile
from pathlib import Path
from dataclasses import replace
from core.transition import CapabilityScope, Receipts, TransitionBinding, path_hash, content_hash, write_exact_file, TransitionRejected
from core.chronicle import Chronicle
from core.replay_engine import replay_chronicle_to_workspace
from core.promotion import promote_transition, PromotionRejected
from core.canonical_json import sha256_bytes
from core.anchor import Anchor
from core.crypto_signing import generate_keypair
from validation.receipt import sign_and_write_receipt

def main():
    results=[]
    def record(name, observed, expected, detail):
        results.append(dict(id=name, observed=observed, expected=expected, outcome='PASS' if observed==expected else 'FAIL', detail=detail))
    with tempfile.TemporaryDirectory(prefix='a717-probe-') as d:
        p=Path(d); target=p/'target'; data=b'probe'; scope=CapabilityScope(path_hash(target),content_hash(data)); binding=TransitionBinding('id','id'); good=Receipts(*([True]*8))
        for field in good.__dataclass_fields__:
            target.unlink(missing_ok=True)
            try: write_exact_file(target,data,scope,replace(good,**{field:'false'}),binding); accepted=True
            except TransitionRejected: accepted=False
            record('truthy-'+field,accepted,False,'malformed string should not authorize; file_exists='+str(target.exists()))
        target.unlink(missing_ok=True)
        write_exact_file(target,data,scope,good,binding); target.unlink()
        try: write_exact_file(target,data,scope,good,binding); accepted=True
        except TransitionRejected: accepted=False
        record('reused-transition-id',accepted,False,'one-shot transition policy probe; same binding reused after deletion')
        # Unsigned but internally consistent log.
        log=p/'log.jsonl'; c=Chronicle(log); h=sha256_bytes(data)
        proposal=c.append('proposal_minted','t',{'relative_path':'f','canonical_path_hash':'x','content_hash':h})
        pre=c.append('preimage_logged','t',{'relative_path':'f','preimage_hash':sha256_bytes(b'')})
        post=c.append('postimage_logged','t',{'relative_path':'f','postimage_hash':h,'content_hex':data.hex()})
        receipt={'receipt_id':'r','transition_id':'t','transition_type':'write_exact_file','canonical_path_hash':'x','content_hash':h,'preimage_hash':sha256_bytes(b''),'postimage_hash':h,'chronicle_events':{'proposal_event_hash':proposal['event_hash'],'preimage_event_hash':pre['event_hash'],'postimage_event_hash':post['event_hash']}}
        try: res=promote_transition(receipt,log); accepted=res['promotion_status']=='eligible'; detail=res['basis']
        except PromotionRejected as e: accepted=False; detail=str(e)
        record('unsigned-unanchored-promotion',accepted,False,detail)
        # Signed log, anchor, signed receipt; event roles deliberately substituted.
        priv,pub=generate_keypair(); slog=p/'signed.jsonl'; s=Chronicle(slog,priv,pub)
        ep=s.append('proposal_minted','t',proposal['payload']); s.append('preimage_logged','t',pre['payload']); s.append('postimage_logged','t',post['payload']); anchor=p/'anchor'; Anchor(anchor,priv,pub).checkpoint(s.last_hash())
        receipt['chronicle_events']={k:ep['event_hash'] for k in receipt['chronicle_events']}; signed=sign_and_write_receipt(p/'receipt.json',receipt,signing_key_hex=priv)
        try: res=promote_transition(signed,slog,pub,anchor); accepted=res['promotion_status']=='eligible'; detail=res['basis']
        except PromotionRejected as e: accepted=False; detail=str(e)
        record('signed-event-role-substitution',accepted,False,detail)
        # Replay path confinement, using a sibling file within the disposable scratch directory.
        c2=Chronicle(p/'escape.jsonl'); c2.append('postimage_logged','t',{'relative_path':'../escaped','content_hex':data.hex(),'postimage_hash':h})
        try: replay_chronicle_to_workspace(c2.path,p/'replay'); accepted=(p/'escaped').exists(); detail='sibling exists='+str(accepted)
        except Exception as e: accepted=False; detail=type(e).__name__
        record('replay-path-confinement',accepted,False,detail)
    print(json.dumps({'probe_scope':'archived prototype only; expectations are proposed hardened invariants, not claims of present contract','results':results},indent=2)); return int(any(r['outcome']=='FAIL' for r in results))
if __name__=='__main__': raise SystemExit(main())
