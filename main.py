import json,os,re
W=re.compile(r'[^\W_]+')
M='happy yay sad hug tired nap anxious calm angry vent excited hype lonely alone bored game'.split()
I=os.getenv('MAKEFUN_INPUT_DIR','/input');O=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
os.makedirs(O,exist_ok=True)
for f in os.listdir(I):
 if f[-3:]=='.in':
  c=json.load(open(f'{I}/{f}','rb'));h=c['history'];d=c['message'];v=W.findall(d);m={x.lower()for x in v};r=[]
  for l in[x[5:]for x in h if x[:5]=='user:']:
   w=W.findall(l)
   if any(len(x)>2 and x.lower()in m for x in w):
    for x in w:
     if x[0].isupper()and x!='I'and x not in r:r.append(x)
  e=list(dict.fromkeys(x for x in v if x[0].isupper()and x!='I'))
  a=f"{c['name']}, {M[M.index(c['mood'])+1]}, "+('tell me about '+' and '.join(r)if r else'tell me more')
  p=[W.findall(x[10:].lower())for x in h if x[:10]=='companion:']
  if any(W.findall(a.lower())==x for x in p):a+=', ok'
  print(json.dumps({'reply':a,'remember':e}),file=open(f'{O}/{f[:-3]}.out','w'))
