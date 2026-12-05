import json,os,re
W=re.compile(r'[^\W_]+')
M=dict(zip('happy sad tired anxious angry excited lonely bored'.split(),'yay sorry rest breathe vent woohoo together game'.split()))
I=os.environ.get('MAKEFUN_INPUT_DIR','/input')
O=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
f=[x for x in os.listdir(I) if x.endswith('.in')][0]
d=json.load(open(I+'/'+f))
n,m,h,g=d['name'],d['mood'],d['history'],d['message']
w=W.findall(g)
s={x.lower() for x in w if len(x)>2}
r=[]
for t in h:
 if t[:6]=='user: ':
  v=W.findall(t[6:])
  if any(len(x)>2 and x.lower() in s for x in v):
   for x in v:
    if x!='I' and x[0].isupper() and x not in r:r.append(x)
e=[x for x in w if x!='I' and x[0].isupper()]
b=[]
for x in e:
 if b and len(b[-1])+1+len(x)<101:b[-1]+=' '+x
 else:b.append(x)
p=n+', '+M[m]+'!'+(' I remember '+', '.join(r)+'.' if r else '')+' always'
c=[t[11:] for t in h if t[:11]=='companion: ']
if c and [x.lower() for x in W.findall(p)]==[x.lower() for x in W.findall(c[-1])]:p+=' dear'
o=O+'/'+f[:-3]+'.out'
os.makedirs(O,exist_ok=True)
open(o,'w',encoding='utf-8').write(json.dumps({'reply':p,'remember':b})+'\n')
os.chmod(o,0o644)
