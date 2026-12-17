#!/usr/bin/env python3
"""GitLab SAST rules against the other rulesets on the same cases (from run records)."""
import json, math, collections, sys, glob
R='/home/user/vygl_evaluation/'
ld=lambda p:{json.loads(l)['id']:json.loads(l) for l in open(R+p)}
def pool(side,a,b):
    d={}; d.update(ld(f'out/final-tsfix/{a}/outcomes.{side}.jsonl')); d.update(ld(f'out/final-h2/{b}/outcomes.{side}.jsonl')); return d
det=lambda o:o['detection']=='detected'; cred=lambda o:det(o) and o['discrimination'] in('discriminated','site_removed')
def conf(S):
    o=[x for x in S.values() if x.get('eligible',True)]; tp=sum(map(det,o)); fn=sum(x['detection']=='not_detected' for x in o); fp=sum(x.get('site_negative')=='flagged' for x in o); tn=sum(x.get('site_negative')=='clean' for x in o)
    p=tp/(tp+fp) if tp+fp else None; r=tp/(tp+fn) if tp+fn else None
    return dict(n=len(o),TP=tp,FP=fp,FN=fn,TN=tn,precision=p,recall=r,f1=(2*p*r/(p+r) if p and r else None),credited=sum(map(cred,o)),detection_unresolved=sum(x['detection']=='unresolved' for x in o),recall_all=tp/len(o))
def mc(b,c):
    n=b+c; return 1.0 if n==0 else min(1.0,2*sum(math.comb(n,i) for i in range(min(b,c)+1))/2**n)
out={}
for corpus,sets in (('heldout (252)',{'A':pool('vygl','heldout-A','heldout2-A'),'B':pool('vygl','heldout-B','heldout2-B'),'C':pool('semgrep-rules','heldout-B','heldout2-B'),'G':ld('out/gitlab/heldout/outcomes.gitlab-sast-rules.jsonl')}),
                    ('dev (319)',{'A':ld('out/final-tsfix/dev-cve-A/outcomes.vygl.jsonl'),'B':ld('out/final-tsfix/dev-cve-B/outcomes.vygl.jsonl'),'C':ld('out/final-tsfix/dev-cve-B/outcomes.semgrep-rules.jsonl'),'G':None})):
    if corpus.startswith('dev'):
        try: sets['G']=ld('out/gitlab/dev/outcomes.gitlab-sast-rules.jsonl')
        except Exception: print('dev: gitlab run not finished'); continue
    sets={k:{i:o for i,o in v.items() if o.get('eligible',True)} for k,v in sets.items()}
    print('##',corpus); out[corpus]={'table':{},'paired':{}}
    for k,S in sets.items():
        c=conf(S); out[corpus]['table'][k]=c
        print(f"  {k} n={c['n']} TP {c['TP']} FP {c['FP']} FN {c['FN']} TN {c['TN']} P {100*(c['precision'] or 0):.1f} R {100*(c['recall'] or 0):.1f} F1 {c['f1'] or 0:.3f} credited {c['credited']} unresolved {c['detection_unresolved']} recall/all {100*c['recall_all']:.1f}")
    G=sets['G']
    for k in ('A','B','C'):
        X=sets[k]; ids=set(X)&set(G); r={}
        for lab,f in (('detected',det),('credited',cred)):
            b=sum(f(X[i]) and not f(G[i]) for i in ids); c=sum(f(G[i]) and not f(X[i]) for i in ids); r[lab]=dict(only_first=b,only_second=c,p=round(mc(b,c),5))
        out[corpus]['paired'][f'{k} vs G']=r; print('  ',k,'vs G',r)
    B,C=sets['B'],sets['C']; ids=set(G)&set(B)&set(C)
    u=dict(G_also_B=sum(det(G[i]) and det(B[i]) for i in ids),G_also_C=sum(det(G[i]) and det(C[i]) for i in ids),union_B_C=sum(det(B[i]) or det(C[i]) for i in ids),union_B_C_G=sum(det(B[i]) or det(C[i]) or det(G[i]) for i in ids),G_only=sum(det(G[i]) and not det(B[i]) and not det(C[i]) for i in ids))
    out[corpus]['overlap']=u; print('  ',u)
    cl=collections.Counter(); tot=collections.Counter()
    for i in G: tot[G[i]['class']]+=1; cl[G[i]['class']]+=det(G[i])
    out[corpus]['G_by_class']={k:[cl[k],tot[k]] for k in tot if tot[k]>=8}; print('   G by class',{k:f'{cl[k]}/{tot[k]}' for k in tot if tot[k]>=9})
json.dump(out,open(R+'out/gitlab/gitlab_tables.json','w'),indent=1)
