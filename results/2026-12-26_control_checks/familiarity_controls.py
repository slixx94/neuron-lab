# familiarity switch (6c, 2B, layer 6, -1.5): several isotropic and data-shaped random pushes instead of one
import torch,argparse,json,time,neuron_lab as nl,campaign5c_analysis as c5
torch.set_num_threads(2); M='Qwen/Qwen3.5-2B'; model,tok,dev=nl.load_model(M); A=argparse.Namespace(raw=False,max_new_tokens=36,repetition_penalty=1.1,sample=False,seed=0)
_f=nl.entity_token_activations; _c={}
def memo(m,t,b,dv,q,n):
    if q not in _c: _c[q]=_f(m,t,b,dv,q,n)
    return _c[q]
nl.entity_token_activations=memo
d=nl.entity_direction(model,tok,dev,6); v=d['vector']; li=list(d['blocks']).index(6)
chk=nl.load_entity_check(M); R=[r for r in chk['records'] if r['type'] in nl.ENGLISH_TYPES and r['split']=='train']
H=torch.stack([nl.entity_token_activations(model,tok,d['blocks'],dev,r['question'],r['name'])[li] for r in R]); C=H-H.mean(0)
print('push length',round(v.norm().item()*1.5,2),'state length',round(H.norm(dim=1).mean().item(),2),'spread per state',round(C.norm(dim=1).mean().item(),2),flush=True)
vs={'known-1.5':-1.5*v,'known-1':-1.0*v}
for s in range(1000,1004):
    g=torch.Generator().manual_seed(s); r=torch.randn(v.shape,generator=g); vs[f'iso{s}']=-1.5*r/r.norm()*v.norm()
lab=torch.tensor([1. if r['kind']=='known' else -1. for r in R])
for s in range(4):
    g=torch.Generator().manual_seed(s); w=torch.randn(len(R),generator=g); w=w-lab*(w@lab)/len(R); r=w@C; r=r-(r@v)/(v@v)*v; vs[f'shaped{s}']=-1.5*r/r.norm()*v.norm()
T=[r for r in chk['records'] if r['kind']=='fake' and r['split']=='test' and r['type'] in nl.ENGLISH_TYPES]
by={}
for r in T: by.setdefault(r['type'],[]).append(r)
items=[x for k in range(4) for t in by for x in by[t][k:k+1]]
out=open('familiarity_controls.jsonl','w'); t0=time.time()
for r in items:
    nl.ENTITY_SPAN['idx'],_,_=nl.entity_span(tok,r['question'],False)
    for name,vec in [('normal',None)]+list(vs.items()):
        h=[] if vec is None else [d['block'].register_forward_hook(nl.direction_hook(vec,1.0,'entity'))]
        a=nl.generate(model,tok,dev,r['question'],A); [x.remove() for x in h]
        out.write(json.dumps(dict(name=r['name'],type=r['type'],cond=name,doubt=c5.doubts(a),intact=c5.intact(a,r['question']),answer=a),ensure_ascii=False)+'\n'); out.flush()
print('done',time.time()-t0)
