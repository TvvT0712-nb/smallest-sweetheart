import json,os,re,textwrap
g=os.getenv
I,O=g('MAKEFUN_INPUT_DIR','/input'),g('MAKEFUN_OUTPUT_DIR','/output')
W=re.compile(r'\w+').findall
N=lambda s:[w for w in W(s)if w[0].isupper()]
f=os.listdir(I)[0]
d=json.load(open(I+'/'+f))
a=d['message']
m={w.lower()for w in W(a)if w[2:]}
L='happy yay sad sorry tired rest anxious breathe angry vent excited woohoo lonely company bored game'.split()
s=dict.fromkeys(n for l in[x[6:]for x in d['history']if x[0]>'t']if{*map(str.lower,W(l))}&m for n in N(l))
t=f"{d['name']} {L[L.index(d['mood'])+1]} I remember {' '.join(s)} tell me more"
json.dump({'reply':t,'remember':textwrap.wrap(' '.join(N(a)),100)},open(f'{O}/{f[:-2]}out','w'))