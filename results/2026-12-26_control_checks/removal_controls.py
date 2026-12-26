# removal control (R1, 0.8B): what does "remove a random direction" take out, compared with other real directions?
import torch,argparse,json,time,re,neuron_lab as nl
torch.set_num_threads(2); M='Qwen/Qwen3.5-0.8B'; model,tok,dev=nl.load_model(M); A=argparse.Namespace(raw=False,max_new_tokens=30,repetition_penalty=1.1,sample=False,seed=0)
Q=json.load(open('jobs/r01_lang_remove.json'))['args']; Q=[Q[i+1] for i,x in enumerate(Q) if x=='--prompt'][:8]
blocks=nl.find_layer_blocks(model); D={k:nl.concept_direction(model,tok,dev,k,18) for k in('language','formality','sentiment','space','corporate')}
pool=torch.cat([torch.cat([d['pairs_a'],d['pairs_b']]) for k,d in D.items() if k not in('language','formality')])   # English sentences only: the formality pairs are German
lang=torch.cat([D['language']['pairs_a'],D['language']['pairs_b']])
L=list(blocks); plans={}
def var(U,li):  # share of the variance between sentences that this direction carries
    X=torch.cat([pool,lang])[:,li]; X=X-X.mean(0); return ((X@U)**2).sum().item()/(X**2).sum().item()
LG=lambda li:(lambda g:g/g.norm())(D['language']['means_a'][li]-D['language']['means_b'][li])
def add(name,f):
    P=[]; vs=[]; cs=[]
    for li,l in enumerate(L):
        u,t=f(li); u=u/u.norm(); P.append((l,u[:,None],t(u).view(1))); vs.append(var(u,li)); cs.append(abs((u@LG(li)).item()))
    plans[name]=P; print(name,'mean share of sentence variance removed',round(sum(vs)/len(vs),4),'|cos| with language',round(sum(cs)/len(cs),3),'max',round(max(cs),3),flush=True)
for k,d in D.items(): add(k,lambda li,d=d:(d['means_a'][li]-d['means_b'][li],lambda u:((d['means_a'][li]+d['means_b'][li])/2)@u))
g=torch.Generator().manual_seed(0); r0=torch.randn(D['language']['vector'].shape,generator=g)
mid=lambda li:lambda u:((D['language']['means_a'][li]+D['language']['means_b'][li])/2)@u
add('iso0',lambda li:(r0,mid(li)))
for s in range(3):
    g=torch.Generator().manual_seed(s+1); w=torch.randn(len(pool),generator=g); add(f'shaped{s}',lambda li,w=w:(w@(pool[:,li]-pool[:,li].mean(0)),mid(li)))
    g=torch.Generator().manual_seed(s+1); 
def pc(li):
    X=pool[:,li]-pool[:,li].mean(0); return torch.linalg.svd(X,full_matrices=False)[2][0],mid(li)
add('PC1',pc)
orth=lambda u,li:u-(u@LG(li))*LG(li)
add('PC1_orth',lambda li:(orth(pc(li)[0],li),mid(li)))
g=torch.Generator().manual_seed(3); w3=torch.randn(len(pool),generator=g)
add('shaped2_orth',lambda li:(orth(w3@(pool[:,li]-pool[:,li].mean(0)),li),mid(li)))
G=set('der die das und ist nicht ein eine zu mit für auf du sie man es ich den dem im von oder sind wird kann'.split()); E=set('the and is not a an to with for on you it of in are will can that or'.split())
out=open('removal_controls.jsonl','w')
for q in Q:
    for name,P in [('normal',None)]+list(plans.items()):
        h=[] if P is None else nl.attach_ablation(blocks,P)
        a=nl.generate(model,tok,dev,q,A); [x.remove() for x in h]; w=re.findall(r'\w+',a.lower()); de=sum(x in G for x in w); en=sum(x in E for x in w)
        out.write(json.dumps(dict(q=q,cond=name,german=de>en,de=de,en=en,answer=a),ensure_ascii=False)+'\n'); out.flush()
print('done')
