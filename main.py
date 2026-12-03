import glob,json,os,re
W=re.compile(r'[^\W_]+').findall
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'thrilling','lonely':'company','bored':'game'}
I=os.environ.get('MAKEFUN_INPUT_DIR','/input');O=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
os.makedirs(O,exist_ok=True)
for p in sorted(glob.glob(I+'/*.in')):
 c=json.load(open(p,encoding='utf-8'));h=c['history'];m=c['message']
 s={w.lower() for w in W(m) if len(w)>2}
 u=[x[6:] for x in h if x[:6]=='user: ']
 o=[x[11:] for x in h if x[:11]=='companion: ']
 r=[]
 for t in u:
  if [w for w in W(t) if len(w)>2 and w.lower() in s]:
   r+=[w for w in W(t) if w[0].isupper() and w!='I' and w not in r]
 y=c['name']+', '+M[c['mood']]+(' '+' '.join(r) if r else '')+' again'
 if o and [w.lower() for w in W(y)]==[w.lower() for w in W(o[-1])]:y+=' again'
 g=[w for w in W(m) if w[0].isupper() and w!='I']
 g=[w for i,w in enumerate(g) if w not in g[:i]]
 b=[];t=''
 for w in g:
  if t and len(t)+1+len(w)>90:b+=[t];t=w
  else:t=t+' '+w if t else w
 if t:b+=[t]
 q=O+'/'+os.path.basename(p)[:-3]+'.out'
 open(q,'w').write(json.dumps({'reply':y,'remember':b[:10]})+'\n')
 os.chmod(q,0o644)
