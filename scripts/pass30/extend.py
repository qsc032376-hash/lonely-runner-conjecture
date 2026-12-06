from pathlib import Path
import json,sys
p=Path(__file__).parent
ns={}
s=(p/'verify.py').read_text()
exec(s[:s.index('profiles=[]')]+s[s.index('def gate('):s.index('beta19=F(1,19)')],ns)
F=ns['F'];gate=ns['gate'];out=[]
old=json.loads((p/'results.json').read_text())['prime_gates']
for r in old['20']:
    if r['status']!='UNKNOWN':continue
    prime=r['p'];assert (F(13,250)*prime).__ceil__()==(F(1,19)*prime).__ceil__()
    row=gate(prime,F(13,250),limit=100000);out.append(row);print(row,file=sys.stderr,flush=True)
print(json.dumps(out,indent=2))
