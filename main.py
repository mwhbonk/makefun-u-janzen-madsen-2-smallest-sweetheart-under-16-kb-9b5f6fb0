import json,os,re
M={'happy':'glad','sad':'hug','tired':'rest','anxious':'calm','angry':'vent','excited':'hype','lonely':'friend','bored':'game'}
w=re.compile(r'[^\W_]+').findall
n=lambda s:[x for x in w(s)if x[0].isupper()and x!='I']
I=os.getenv('MAKEFUN_INPUT_DIR','/input');O=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
f=os.listdir(I)[0]
c=json.load(open(I+'/'+f));m=c['message'];H=c['history']
g={x.lower()for x in w(m)if len(x)>2}
r=[]
for l in H:
 if l[:6]=='user: 'and any(x.lower()in g for x in w(l[6:])if len(x)>2):r+=n(l[6:])
r=list(dict.fromkeys(r))
p=c['name']+', '+M[c['mood']]+', thinking of you'
if r:p+='; I remember '+', '.join(r)
h=[l[11:]for l in H if l[:11]=='companion: ']
if h and w(p.lower())==w(h[-1].lower()):p+=' again'
open(O+'/'+f[:-3]+'.out','w').write(json.dumps({'reply':p,'remember':list(dict.fromkeys(n(m)))})+'\n')
