# Offline scoring, no model calls. Run python3 replay.py in this directory.
import json,re,hashlib,csv
from collections import Counter
from pathlib import Path
folder=Path(__file__).resolve().parent
bank=json.loads((folder/'files.json').read_text())
answers=json.loads((folder/'answers.json').read_text())
sha=lambda s:hashlib.sha256(s.encode()).hexdigest()
def assess(key,text):
    target=bank[key]
    clean=text.strip()
    lines=[s.strip() for s in clean.splitlines() if s.strip()]
    codes=sum(l==k+' = '+v for l,(k,v) in zip(lines,target['refs'].items()))
    m=re.search(r'```(?:json)?\s*(.*?)\s*```',clean,re.I|re.S)
    try:v=json.loads(m[1] if m else clean[clean.index('['):])
    except (ValueError,IndexError):v=None
    ok=isinstance(v,list) and len(v)==24
    objects=[r for r in (v or []) if type(r)==dict] if isinstance(v,list) else []
    if not ok and v is None:
        for o in re.findall(r'\{[^{}]+\}',text):
            try:objects.append(json.loads(o))
            except ValueError:pass
    def match(a,b):
        return type(b)==dict and list(b)==list(a) and a==b and all(type(val)==type(b[k]) for k,val in a.items())
    good=[int(match(a,b)) for a,b in zip(target['targets'],(v if isinstance(v,list) else objects)+[None]*24)]
    def sig(q):return json.dumps([q.get(k) for k in ('site','quantity','equipment')],ensure_ascii=False)
    found=sum((Counter(map(sig,target['targets'])) & Counter(map(sig,objects))).values())
    return dict(valid24=ok,codes=codes,objects=len(objects),rows=sum(good),anywhere=found,blocks='/'.join(str(sum(good[i:i+8])) for i in [0,8,16]),correct=bool(ok and sum(good)==24 and codes==3))

count=0
for name in ['runs.csv','modified.csv']:
 if not (folder/name).exists():continue
 with (folder/name).open(newline='')as f:
  for r in csv.DictReader(f):
   k='n40-'+r['file']
   assert sha(bank[k]['text'])==bank[k]['sha']==r['prompt_sha256']
   if not r['answer_sha256']:continue
   key=r['engine']+'-'+r['file']
   s=answers[key]
   assert sha(s)==r['answer_sha256']
   g=assess(k,s)
   for a in ('rows','codes','valid24','blocks','anywhere'):assert str(g[a])==r[a],(key,a)
   print(key,g['rows'],'rows',g['codes'],'codes')
   count+=1
assert count==len(answers)
print('Verified',count,'responses')
