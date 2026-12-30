import os,subprocess,sys,json,shutil,re,time,traceback,csv,collections
from pathlib import Path
from PIL import Image
root=Path('season5');shots=root/'shots';data=root/'data';cp=Path('private/fifth');game=Path('private/five/Palace.1-0')
s=subprocess.Popen([os.environ['CARGO_TARGET_DIR']+'/release/bridge5'],stdin=-1,stdout=-1,text=True)
n=1
def key(seq='',shot=''):
 global state,z,screen
 s.stdin.write(seq+'\n');s.stdin.flush()
 state=s.stdout.readline().strip()
 if not state:raise Exception('stopped')
 screen=state.split('"')[1];z=Path('private/view.txt').read_text().splitlines()
 with open('private/fivekeys','a') as f:print(n,seq,state[:90],file=f)
 if shot:snap(shot)
def snap(shot):
 p=shots/f'{n:02}-{shot}.png'
 while p.exists():p=p.with_stem(p.stem+'b')
 Image.frombytes('RGB',(720,400),Path('private/view.rgb').read_bytes()).save(p)
 with open(data/"pages.jsonl","a") as f:print(json.dumps(dict(frame=p.stem,lines=z)),file=f)
 return p.stem
def show(seq='',shot=''):
 key(seq,shot);print(state);print('\n'.join(z))
def go(v,enter=True):
 assert screen=='Main',state
 j=(v-int(state.split('[')[1].split(',')[0]))%17
 key('d'*j+('e' if enter else ''))
def numeric(s):return int(re.sub('[^0-9-]','',s) or '0')
def panel(z,n,stage):
 ret=[]
 for i,s in enumerate(z):
  if not s.startswith('PLAYER|'):continue
  _,slot,name,bars,status=s.split('|');x=z[i:i+26];b=bars.split(',')
  def attr(j):return x[j][13:29].split('■')[0].strip()
  info=dict(week=n,stage=stage,slot=int(slot),name=name,role=x[3][7:25].strip(),natural=x[3][34:52].strip(),age=numeric(x[2][22:25]),foot='left' if 'left foot' in x[6] else 'right' if 'right foot' in x[6] else '?',fitness=attr(7),energy=attr(8),confidence=attr(6),availability=status,wage=numeric(x[4][46:52]),deal=x[11][18:31].strip(),remaining=numeric(x[12][18:25]),value=numeric(x[12][37:52]),games=numeric(x[20][16:21]),goals_or_conceded=numeric(x[20][22:27]),instructions=' / '.join(v[18:35].strip() for v in x[14:19]),flags=', '.join(t[38:-1].strip().rstrip('√').strip() for t in x[14:21] if '√' in t[37:]),retiring='Retiring' in x[11],rating=x[23][9:30].split('■')[0].strip())
  info.update(zip('stopping one_on_one handling kicking penalty_stopping tackling blocking marking clearing jumping short long crossing dribbling touch space power accuracy heading_power heading_accuracy penalties free_kicks'.split(),b));ret.append(info)
 return ret
def money(z):
 a=z[26:51];return [numeric(a[j][:39]) for j in range(5,20,2)]+[numeric(a[j][39:]) for j in range(3,20,2)]
def score(r):
 a,b=r[1][:20],r[3][:20];return (numeric(a[16:]),numeric(b[16:])) if 'CRYSTAL' in a else (numeric(b[16:]),numeric(a[16:]))
def fmt(sc):return '–'.join(map(str,sc)) if sc else ''
def skill(p):
 ks=list(p)[-22:]
 ix={'goalkeeper':[0,1,2,4],'sweeper':[5,6,8,11],'centre back':[5,6,7,9],'defensive midfield':[5,7,10,11],'central midfield':[10,11,13,14],'forward midfield':[10,13,14,17],'centre forward':[15,17,18,19],'striker':[13,15,16,17]}.get(p['role'],[5,7,12,13] if 'back' in p['role'] else [10,12,13,14])
 return sum(int(p[ks[j]]) for j in ix)
def roster():
 global L,Z
 assert screen=='Main'
 key('7')
 Z=subprocess.check_output([os.environ['CARGO_TARGET_DIR']+'/release/cards5',str(game.resolve())],cwd=os.environ['ONENIL_ROOT']+'/.cache/One-Nil96',text=True).splitlines()
 L=panel(Z,n,'pre')
def note(action,reason):
 with open(data/'notes.jsonl','a') as f:print(json.dumps(dict(week=n,action=action,reason=reason)),file=f)
def person(k):
 if k=='Patterson':k='D Patterson'
 return next(p for p in L if p['name']==k or p['name'][2:]==k)
def back():
 for _ in range(6):
  if screen=='Main':return
  key('x')
def step(seq):
 for ch in seq:key(ch)
def point(k):
 roster();i=person(k)['slot'];go(1);key(('r' if i>20 else '')+'a'+'d'*((i-1)%20))
 if 'Age' not in z[1]:key('i')
 assert person(k)['name'] in z[1]
def menu(k,j):
 point(k);key('sa'+'d'*(j-1)+'e',k.replace(' ',''))
def scan():
 out=[]
 for i in range(400):
  key('a' if not i else 'd')
  if 'Age' not in z[1]:break
  k=[z[1][2:18].strip(),numeric(z[1][21:25]),z[2][7:25].strip(),numeric(z[11][36:53]),numeric(z[3][46:52]),z[22][9:31].strip(' ■'),z[1][31:53].strip(' -')]
  if k in out:break
  out.append(k)
 return out
def markets():
 global lists
 go(3);key('a')
 if 'Age' not in z[1]:key('i')
 lists={}
 for side in ['domestic','foreign']:
  if side=='foreign':key('ra')
  snap(side);lists[side]=scan()
 with open(data/'market.jsonl','a') as f:print(json.dumps(dict(week=n,**lists)),file=f)
 key('x')
def targets():
 print([(i,*x[:4]) for v in lists.values() for i,x in enumerate(v) if x[1]<22 and x[3]<400000])
def filters(indices):
 for i in indices:key('a'+'d'*i+'e')
 key('z'+'u'*8,'filters')
def search():
 global found
 key('e','found')
 if 'Age' not in z[1]:return
 found=scan()
 with open(data/'scout.jsonl','a') as f:print(json.dumps(dict(week=n,results=found)),file=f)
 print(len(found),[(i,x[0],x[1],x[2],x[3],x[5]) for i,x in enumerate(found) if x[1]<=21 and x[3]<335001][:18])
def inspect(i):
 key('a'+'d'*i,'player'+str(i));key('i','skill'+str(i))
 im=Image.frombytes('RGB',(720,400),Path('private/view.rgb').read_bytes())
 print(i,found[i][:5], [sum(im.getpixel((9*j+1,16*r+1))[0]>50 for j in range(21,53)) for r in range(6,16)])
 key('i')
def intake(seq):
 go(1)
 for i in seq:key('ha'+'d'*i+'eade')
 snap('intake');key('x');roster()
def slots():return [x[59:72].strip() for x in z[1:12]+z[13:16]]
def lineup(names):
 roster();wanted=[person(x)['name'] for x in names]
 assert len(set(wanted))==14
 for retry in range(5):
  go(1);key('a')
  def move(slot):key(('r' if (slot>20)!=('RESERVES' in z[0]) else '')+'a'+'d'*((slot-1)%20))
  for startslot,end in [(1,11),(12,14)]:
   for k in wanted[startslot-1:end]:
    key('a' if 'FIRST TEAM' in z[0] else 'ra')
    current=slots()
    if k in current[startslot-1:end]:continue
    dest=next(j for j in range(startslot,end+1) if current[j-1] not in wanted[startslot-1:end])
    old=person(k)['slot']
    if k in current:old=current.index(k)+1
    move(old)
    if 'Age' not in z[1]:key('i')
    if k not in z[1]:break
    key('e');move(dest);key('e')
   else:continue
   break
  key('a' if 'FIRST TEAM' in z[0] else 'ra');snap('XI');key('ra','B');key('x');roster()
  if {p['name'] for p in L if p['slot']<=11}==set(wanted[:11]) and {p['name'] for p in L if 12<=p['slot']<=14}==set(wanted[11:]):return
 raise Exception('XI')
def start():
 global ht,ft,played
 go(0,False);roster();snap('desk')
 dest=cp/f'pre{n:02}.1-0';assert not dest.exists()
 shutil.copy(game,dest);ht=ft=None;played=bool(Z[13][2:17].strip(' -'))
 key('e')
def ask():return state.split('"')[3] if screen=='Asked' else screen
short=set()
def finish():
 global n,ht,ft
 for i in range(60):
  a=ask()
  if screen=='Main':
   assert 'Week played' in state,state
   key('7');dest=cp/f'{n:02}.1-0';assert not dest.exists();shutil.copy(game,dest)
   roster();print(n,ht,ft,Z[0][:20],Z[13][2:17]);n+=1;return
  if screen=='MatchBoard':
   tag=state.split('"')[3].split()[0];snap(tag)
   if tag=='Interval':ht=score(z)
   elif tag=='Result':ft=score(z)
   else:print(state);return
   key('s');continue
  if screen=='TeamScreen':
   snap('half' if ht else 'team');return
  if a=='Trial':
   who=next((p['name'] for p in L if p['deal']=='on trial' and p['name'] in z[1]),None)
   if not who:return
   snap('trial-'+who[2:]);note(('Offer ' if who in short else 'Pass ')+who,'Age and role shortlist set before settlement.')
   key('e' if who in short else 'x')
   if ask()=='Trial' and who in z[1]:return
   continue
  snap(a)
  if a in ['CupDraw','WeekNews','Honours','Promoted','Relegated','ContractTold','ContractOver','YouthSigned','MonthAward']:key('s')
  elif a in ['Statement','FriendlyNotice','JobAnnouncement']:key('x')
  elif a=='Job':note('Decline move','Stay at Palace');key('n')
  else:return
 raise Exception('loop')
