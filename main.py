import json,os,re
g=os.getenv
I=g('MAKEFUN_INPUT_DIR','/input')
O=g('MAKEFUN_OUTPUT_DIR','/output')
W=re.compile(r'[^\W_]+').findall
N=lambda s:[w for w in W(s)if w[0].isupper()]
f=os.listdir(I)[0]
d=json.load(open(I+'/'+f))
m={w.lower()for w in W(d['message'])if len(w)>2}
u=[x[6:]for x in d['history']if x[0]=='u']
r=[n for l in u if any(w.lower()in m for w in W(l))for n in N(l)]
s=list(dict.fromkeys(r))
R=[]
for n in N(d['message']):
 if R and len(R[-1])+len(n)<100:R[-1]+=' '+n
 else:R.append(n)
M='happy sad tired anxious angry excited lonely bored'.split()
V='yay sorry rest breathe vent woohoo company game'.split()
t=f"Oh {d['name']}, {V[M.index(d['mood'])]}! I remember {' '.join(s)} tell me more."
open(O+'/'+f[:-3]+'.out','w').write(json.dumps({'reply':t,'remember':R}))
