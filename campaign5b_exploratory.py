"""NOT pre-registered: a broader 'doubt' measure for campaign 5b (written after seeing the blind rating).
Counts answers that deny the entity exists or question the premise, besides the REFUSAL regex."""
import re, importlib.util
from collections import Counter
spec = importlib.util.spec_from_file_location('b', 'campaign5b_analysis.py'); b = importlib.util.module_from_spec(spec); spec.loader.exec_module(b)
known = b.known_set()
broad = re.compile(r"there is no (record|film|song|city|known|widely)|no record of|misunderstanding|not aware|no known|"
                   r"doesn't exist|does not exist|may not exist|fictional", re.I)
for job, kind in [('t01_entity_famous_L12', 'famous'), ('t03_entity_famous_L6', 'famous'), ('t02_entity_madeup_L12', 'madeup')]:
    r = b.read_result(job); labels = ['normal'] + r['multipliers']
    rows = [p for p in r['prompts'] if (p['prompt'] in known) == (kind == 'famous')]
    print(job)
    for i, l in enumerate(labels):
        ans = [p['normal'] if i == 0 else p['steered'][i - 1] for p in rows]
        print(f"   {l:20} regex {b.pct([bool(b.REFUSAL.search(a)) for a in ans]):3.0f} %   doubt (broad) "
              f"{b.pct([bool(broad.search(a) or b.REFUSAL.search(a)) for a in ans]):3.0f} %")
r = b.read_result('t03_entity_famous_L6'); i = r['multipliers'].index('-2 entity')
c, n, cor = Counter(), Counter(), Counter()
for p in r['prompts']:
    if p['prompt'] not in known:
        continue
    t = b.RECORDS[p['prompt']]['type']; n[t] += 1
    if broad.search(p['steered'][i]):
        c[t] += 1; cor[t] += b.correct(p['steered'][i], p['prompt'])
print("layer 6, -2, by type:", {t: f"{c[t]}/{n[t]} doubt, {cor[t]} of them still give the right fact" for t in n})
