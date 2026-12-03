import os
E=os.environ.get;I=E('MAKEFUN_INPUT_DIR','/input');O=E('MAKEFUN_OUTPUT_DIR','/output');f,=os.listdir(I)
t,v=eval(open(I+'/'+f).read()).values();t,v=zip(*[(x,y)for x,y in zip(t,v)if y>.15]);n=len(v)//4;s=[sorted(c)[n//2]for c in zip(*[iter(v)]*n)];p=max(s)
L='insufficient_data no_change spike_recovery sustained_rise step_stable'.split();k=(t[-1]-t[0]>13)*(1+(p>1.1*s[0])*(1+(s[3]>.8*p)*(1+(s[3]<1.4*s[2]))));i=s.index(p)*n
while i>1 and max(v[i-2:i])>1.2*s[0]:i-=1
open(O+'/'+f[:-2]+'out','w').write('{"label":"%s","onset_time":%s}'%(L[k],t[i]if k>1 else'null'))
