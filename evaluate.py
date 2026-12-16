"""Compare site-level predictions on a common, protein-weighted test set."""
import argparse, csv, json, math, random, statistics
from collections import defaultdict
from itertools import combinations
from pathlib import Path

def read_rows(path, required):
    with open(path, newline='', encoding='utf-8-sig') as f:
        tab=csv.DictReader(f)
        if not set(required).issubset(tab.fieldnames or ()):
            raise ValueError(f"{path}: expected columns {', '.join(required)}")
        return list(tab)

def finite(v):
    v=float(v)
    if not math.isfinite(v):
        raise ValueError("Observed and predicted values must be finite")
    return v

def summarize(stats):
    mae,mse,acc=map(statistics.mean,zip(*stats))
    return [mae,math.sqrt(mse),acc]

def evaluate(path, models, pairs_path=None, draws=2000, seed=42):
    if len(models)<2 or len(set(models))!=len(models):
        raise ValueError("Provide at least two distinct prediction columns")
    if draws<100: raise ValueError("Use at least 100 bootstrap draws")
    site={}; groups={}; by_prot=defaultdict(list)
    for r in read_rows(path,('protein','site','group','observed',*models)):
        p,g=r['protein'].strip(),r['group'].strip()
        if not p or not g: raise ValueError("Protein and group must be non-empty")
        key=p,int(r['site'])
        if key in site: raise ValueError(f"Duplicate site: {key}")
        if groups.setdefault(p,g)!=g: raise ValueError(f"Mixed groups for {p}")
        site[key]=[finite(r[k]) for k in ('observed',*models)]
        by_prot[p].append(key[1])
    pairs=defaultdict(list)
    if pairs_path:
        seen=set()
        for r in read_rows(pairs_path,('protein','site_a','site_b')):
            p=r['protein'].strip(); a,b=sorted((int(r['site_a']),int(r['site_b'])))
            if a==b or (p,a,b) in seen or (p,a) not in site or (p,b) not in site:
                raise ValueError(f"Invalid or duplicate pair: {(p,a,b)}")
            seen.add((p,a,b));pairs[p].append((a,b))
    else:
        for p,ks in by_prot.items(): pairs[p]=list(combinations(sorted(ks),2))
    pooled=defaultdict(list); counts=[0,0,0]; ties=0
    for p in sorted(by_prot):
        eligible=[]
        for a,b in pairs[p]:
            u,v=site[p,a],site[p,b]
            if u[0]==v[0]:
                ties+=1;continue
            eligible.append((a,b,u,v))
        if not eligible: continue
        used=set(k for a,b,*_ in eligible for k in (a,b))
        vals=[]
        for j in range(1,len(models)+1):
            e=[abs(site[p,k][0]-site[p,k][j]) for k in sorted(used)]
            def score(u,v):
                diff=(u[0]-v[0])*(u[j]-v[j])
                return 0.5 if diff==0 else float(diff>0)
            vals.append((statistics.mean(e),statistics.mean(t*t for t in e),
                         statistics.mean(score(u,v) for _,_,u,v in eligible)))
        pooled[groups[p]].append(vals)
        counts[0]+=1;counts[1]+=len(used);counts[2]+=len(eligible)
    if not pooled: raise ValueError("No eligible pairs with unequal observed values")
    gs=[pooled[k] for k in sorted(pooled)]
    aggregate=lambda sets,j:summarize(row[j] for rows in sets for row in rows)
    metrics=[aggregate(gs,j) for j in range(len(models))]
    rng=random.Random(seed)
    sims=[[[] for _ in range(3)] for _ in models]
    if len(gs)>1:
        for _ in range(draws):
            sample=rng.choices(gs,k=len(gs))
            base=aggregate(sample,0)
            for j in range(1,len(models)):
                for i,(v,b) in enumerate(zip(aggregate(sample,j),base)):
                    sims[j][i].append(v-b)
    names=('mae','rmse','pair_accuracy')
    def ci(v):
        if not v: return None
        v=sorted(v);return [v[int(.025*len(v))],v[min(int(.975*len(v)),len(v)-1)]]
    return {"proteins":counts[0],"sites":counts[1],"pairs":counts[2],"excluded_observed_ties":ties,
        "groups":len(gs),"baseline":models[0],
        "models":{m:{n:v for n,v in zip(names,metrics[j])} for j,m in enumerate(models)},
        "vs_baseline":{m:{n:{"delta":metrics[j][i]-metrics[0][i],"ci95":ci(sims[j][i])}
                       for i,n in enumerate(names)} for j,m in enumerate(models) if j}}

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('predictions');ap.add_argument('models',nargs='+',help='Baseline column first')
    ap.add_argument('--pairs');ap.add_argument('--seed',type=int,default=42)
    ap.add_argument('--draws',type=int,default=2000);ap.add_argument('--out',type=Path)
    args=ap.parse_args()
    try: data=evaluate(args.predictions,args.models,args.pairs,args.draws,args.seed)
    except (ValueError,OSError,KeyError) as e: ap.error(str(e))
    result=json.dumps(data,indent=2)+'\n'
    if args.out: args.out.write_text(result,encoding='utf-8')
    else: print(result,end='')

if __name__=='__main__': main()
