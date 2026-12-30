sys.dont_write_bytecode=True
sys.path.insert(0,str(root/'manager'))
from pairing import automatic,load_side,roles,symbols
import functools
def log(file,**values):
 with (data/(file+'.jsonl')).open('a')as f:print(json.dumps(dict(week=n,**values),ensure_ascii=False),file=f)
def tactics(lines):return [x[34:54].strip() for x in lines[15:23]]
def scanclub():
 global opposition,scout,weak,threats
 go(2);scout=z[:];snap('preview')
 print('scout',scout[0][22:37],Z[13][2:17])
 if scout[0][22:37]!=Z[13][2:17]:back();return False
 key('sa')
 if 'Age' not in z[1]:key('i')
 opposition={}
 for i in range(1,15):
  if i>1:key('d')
  card=z[:];name=card[1][2:18].strip();key('i')
  im=Image.frombytes('RGB',(720,400),Path('private/view.rgb').read_bytes())
  bars=[sum(im.getpixel((9*j+1,16*r+1))[0]>50 for j in range(21,53)) for r in range(1,23)]
  if i in (2,10):snap('bars')
  key('i')
  if i in (4,11):snap('card')
  role=card[2][7:25].strip()
  val=sum(bars[j]for j in ([0,1,2,4]if i==1 else [5,6,7,9]if 'back' in role or role=='sweeper' else [10,12,13,14]if 'midfield' in role or 'winger'in role else [15,16,17,19]))
  opposition[name]=dict(slot=i,role=role,energy=card[7][13:29].split('■')[0].strip(),foot=card[5][37:51].strip(),bars=bars,value=val,details=card[13:21])
 back()
 threats=sorted([k for k,p in opposition.items() if 5<=p['slot']<=11 and 'back' not in p['role']],key=lambda k:-opposition[k]['value'])[:2]
 weak=min([k for k,p in opposition.items()if p['role'] in ['left back','right back'] and p['slot']<=11],key=lambda k:opposition[k]['value'],default=None)
 log('scouting',team=scout[0][22:37],cards=opposition,threats=threats,weak=weak,settings=tactics(scout))
 return True

def recruit():
 if len(L)<40 and n<=54 and not any(p['deal']=='on trial' for p in L):
  intake([(j*5+3*n)%14 for j in range(40-len(L))])
  for p in L:
   if p['deal']=='on trial' and skill(p)>=39-3*(17-p['age'])-2*(n>=23 and p['role'] in ['centre forward','goalkeeper','left back']) and len([q for q in L if q['deal']!='on trial' or q['name'] in short])<39:
    short.add(p['name']);note('Pursue '+p['name'],f"{p['role']}, {skill(p)} cells at {p['age']}. Leave a trial vacancy.")
def staff():
 for role in ['assistant','physio','scout']:
  key('a');best=[]
  for j in range(450):
   row=[z[i][59:76].strip(' │')for i in [4,8,10,14,16]]
   if row in best:break
   best.append(row)
   if 'Crystal Palace' in z[10]:snap(role);print(role,j,row)
   key('d')
  print(best[:1]);key('i')
  with (data/'staff.jsonl').open('a')as f:print(json.dumps(dict(week=n,role=role,options=best)),file=f)
 back()
def target(lines,j):return lines[j][59:72].strip()
def plan(lines,opp,style='wide'):
 # Prioritize the most dangerous players, then find the least costly distinct assignments.
 ours=load_side(lines);theirs=load_side(opp)
 available=[i for i,v in ours.items() if 2<=v<=11 and target(lines,i)]
 priority=[j for j,v in theirs.items() if v>=3 and target(opp,j)]
 priority.sort(key=lambda j:-(55*(theirs[j]>=12)+25*(theirs[j]>=9)+opposition.get(target(opp,j),{}).get('value',45)+20*(target(opp,j)in threats)))
 if style=='one':priority=priority[:1]
 preferred={3:[8,11],4:[7,10],5:[9,6],6:[6,5],7:[8,4],8:[7,3],9:[5,6],10:[4,8],11:[3,7],12:[2,5],13:[2,5]}
 def cost(i,j):
  p=person(target(lines,i));v=ours[i];u=theirs[j]
  return (0 if v==preferred[u][0] else 5 if v in preferred[u] else 12 if v in (2,3,4,5) and u>=9 else 22)+max(0,opposition.get(target(opp,j),{'bars':[13]*22})['bars'][15]-int(p['marking']))+6*('previous y/c' in p['flags'])
 @functools.lru_cache(None)
 def solve(k,left):
  if k==len(priority) or not left:return (0,())
  return min((cost(i,priority[k])+rest,((i,priority[k]),)+path) for i in left for rest,path in [solve(k+1,tuple(x for x in left if x!=i))])
 total,path=solve(0,tuple(available))
 return dict(path),total,priority[len(path):]
def candidates():
 global chosen,friendly
 friendly='Friendly' in Z[21];t=tactics(scout);direct=t[2]=='long passes';out=[]
 def quality(p):
  tired=p['energy'] in ['nearly dead','exhausted','can just walk','can hardly run','very tired','can barely walk','knackered','done in',"can't play"]
  return skill(p)+48*(n==56 and p['name'] in ['A Pick','M Donovan'])+30*(p['name']=="P O'Driscoll" and friendly and n>=23)+36*(p['name']=={1:'P Townsley',2:'C Callaway',3:'A Pick',4:'V Robert'}.get(n))+10*(p['age']<=19 and p['games']<2 and friendly)-13*tired-3*('previous y/c' in p['flags'])+(20 if friendly else (16 if n%4==0 and n<48 else 4))*(p['age']<18 and p['games']<3)+8*(p['age']<=20 and p['games']==0 and ((n%3==0 and n<48) or friendly))+3*(p['natural']==p['role'])+int(p['jumping'])*direct*.15
 pool=sorted([p for p in L if p['availability']=='ok' and p['deal'] not in ['on trial','listed']],key=quality,reverse=True)
 for shape,groups in [('442','G C C b B D m F W ¢ $'),('442s','G S C b B D m F W ¢ $'),('532','G S C C b B D F W ¢ $'),('451','G C C b B D m Ç F W ¢'),('352','G C C S D m Ç F W ¢ $'),('442w','G C C b B D w F W ¢ $'),('442m','G C C b B D Ç m M ¢ $'),('442r','G C C b B D m F M ¢ $'),('451w','G C C b B D Ç w F W ¢'),('442c','G C C b B D Ç F W ¢ $'),('442ss','G C C b B D m F W $ $')]:
  used=[]
  for sym in groups.split():
   role=['goalkeeper','sweeper','centre back','left back','right back','defensive midfield','central midfield','left midfield','right midfield','forward midfield','left winger','right winger','centre forward','striker'][symbols.index(sym)]
   p=next((x for x in pool if x not in used and x['role']==role),None)
   if not p:break
   used.append(p)
  if len(used)!=11:continue
  rows=['']+[' '*59+p['name'].ljust(13)+' '+sym for p,sym in zip(used,groups.split())]
  pairs,cost,gaps=plan(rows,scout)
  raw=sum(quality(x)for x in used)
  if weak and 'zonal' in t[7]:
   lane='right' if 'left' in opposition[weak]['role'] else 'left'
   raw+=sum(5 for x in used if lane in x['role'] and 'back' not in x['role'] and x['foot']==lane)
  value=raw-.32*cost-13*len(gaps)+10*(shape=='532' and direct)+18*(shape=='442')-13*(shape=='451' and n>=23)+3*(shape=='451' and 'sag' in t[5])+8*(shape=='442w' and weak and 'right' in opposition[weak]['role'] or False)
  out.append(dict(shape=shape,value=round(value,1),base=round(raw,1),xi=[x['name'] for x in used],pairs=pairs,gaps=gaps,cost=cost))
 assert out,[(x['name'],x['role']) for x in pool]
 out.sort(key=lambda x:-x['value']);chosen=out[0];picks=chosen['xi'][:]
 for category in [['centre back','right back','left back','sweeper','defensive midfield'],['centre forward','striker'],['goalkeeper']]:
  opts=[x for x in pool if x['role'] in category and x['name']not in picks]
  if not opts:opts=[x for x in pool if x['name'] not in picks and x['role'] in ['left winger','right winger','forward midfield','central midfield']]
  pick=max(opts,key=lambda x:quality(x)+40*(x['name']=="P O'Driscoll" and n in (23,24,25))+ (24 if x['age']<18 and x['games']<3 else 0))
  picks.append(pick['name'])
 log('candidates',choices=out,bench=picks[11:])
 note('Select '+chosen['shape']+' over '+(out[1:] or out)[0]['shape'],f"{chosen['value']} vs {(out[1:] or out)[0]['value']} after condition and pairing costs. Watch {', '.join(threats)}. Test {weak or 'the space outside their central defenders'}.")
 lineup(picks)
def switches():
 t=tactics(scout);deep='sag' in t[5];direct='full' in t[4] or not deep
 desired=['push forward' if deep or 'stay' in t[0] else ('push forward' if n>=1 else 'stay back'),'pass quickly' if direct or 'hard' in t[3] else 'keep the ball','long passes' if direct else 'short passes','avoid injury','half pitch' if 'trap' in t[6] or 'quickly' in t[1] else 'full pitch','stand ground' if 'keep' in t[1] else 'sag back to box','play safe','man to man']
 if n>=47:
  desired[4]='half pitch' if 'trap' in t[6] else 'full pitch'
  desired[5]='stand ground'
  desired[6]='play safe'
  desired[1]='pass quickly'
  desired[3]='go in hard'
  note(' / '.join(desired),'Drop the high trap, hold the line and contest the first challenge. Preserve avoid-injury locks. Prefer two forwards.')
 elif n>=23:
  high='zonal' in t[7] or t[0]=='push forward' and t[2]=='short passes'
  desired[4]='full pitch' if high else 'half pitch'
  desired[5]='stand ground' if high else 'sag back to box'
  desired[6]='offside trap' if t[2]=='long passes' or high else 'play safe'
  desired[1]='pass quickly'
  note(' / '.join(desired),('Contest short build-up or zonal outlets higher even against the trap.' if high else 'Limit pursuit, let the two banks recover.')+' Use our trap against direct play or behind the higher press. Quick release after regaining the ball.')
 else:
  note(' / '.join(desired),'Full pressure or stand ground favours bypassing the first line even against a deep block. Otherwise combine short. Limit pursuit against the trap or quick release. Check personal locks.')
 key('t')
 for j in range(8):
  if tactics(z)[j]!=desired[j]:key('a'+'d'*j+'e')
 snap('settings');assert tactics(z)==desired,(tactics(z),desired)
 key('x')
def panels():
 first=z[:];step('sa')
 if 'Age' not in z[1]:key('i')
 cards=[]
 for i in range(1,12):
  if i>1:key('d')
  if target(first,i)!=z[1][2:18].strip():break
  cards.append(dict(name=target(first,i),mark=z[17][18:34].strip(),personal=z[17][34]=='P',settings=[v[18:35].strip()for v in z[13:17]],condition=z[7][13:29].split('■')[0].strip(),flags=[v[37:53]for v in z[13:21]if '√'in v]))
 key('x');return cards
def assign(stage,opp,override=True):
 global lastmap
 mine=z[:];mapping,cost,gaps=plan(mine,opp);before=panels();actual=[]
 if len(before)!=11:return
 note(stage+' mark '+str(mapping),'Mirror lanes and protect both forwards. '+('Leave slots '+str(gaps)+' free before sacrificing outlets.' if gaps else 'All priority targets covered.')+' Automatic can tie up forwards, a lone marker leaves multiple outlets.')
 step('s')
 for i in range(2,12):
  if mine[i][73]=='S':continue
  goal=target(opp,mapping[i])[2:] if i in mapping else 'Protect zone'
  step('a'+'d'*(i-1)+'tadddd')
  for j in range(14):
   if z[17][18:31].strip()==goal and z[17][34]=='P':break
   key('e')
  if i in (3,10):snap(stage+'mark')
  actual.append([i,goal,z[17][18:35]])
  # Slot two may be a CB after sorting. Never infer the post from its index.
  role=mine[i][73]
  if override and role in 'CbB' and n>=10:
   overlap=n<47 and role=='B' and 'w' not in [r[73] for r in opp[1:12]] and int(person(target(mine,i))['crossing'])>=10
   requested='push forward' if overlap else 'stay back'
   if requested not in z[13] or z[13][34]!='P':
    key('a')
    for j in range(3):
     if requested in z[13] and z[13][34]=='P':break
     key('e')
    snap('post')
    note('Set '+target(mine,i)+' to '+requested,('Right overlap, no opposing left winger.' if overlap else 'Protect central cover or exposed lane.')+' Read back '+z[13][18:35])
  elif override and i in (3,4,5,6) and 'push forward' in z[13] and role in 'CbB':
   key('a')
   for j in range(3):
    if 'stay back' in z[13]:break
    key('e')
  key('x')
 key('x');after=panels()
 log('marks',stage=stage,before=before,requests=actual,after=after,gaps=gaps)
 lastmap=after;snap(stage+'XI')
 print('checks',sum(x[1]==x[2][:13].strip() for x in actual),len(actual))
def setup():
 global opp
 snap('team');step('uue');snap('opponent');opp=z[:];opcards=panels();step('edd')
 log('opponents',stage='start',cards=opcards,settings=tactics(opp))
 if 'man to man' in opp[22] and z[10][73]=='¢' and z[11][73]=='$':
  us=load_side(z);them=load_side(opp)
  a=automatic(them,us);b=automatic(them,{**us,10:13})
  def weight(j):return skill(person(target(z,j))) if us[j]>=5 else 0
  freed=sum(weight(j) for j in set(a.values())-set(b.values()))
  lost=sum(weight(j) for j in set(b.values())-set(a.values()))
  note('Try two strikers' if freed>lost else 'Keep centre forward',f'Uncovered gain {freed}, loss {lost} in role cells from the two predicted maps.')
  if freed>lost:
   step('sa'+'d'*9+'bx');snap('two');step('uue');log('opponents',stage='two',cards=panels(),settings=tactics(z));step('edd')
 assign('open',opp)
def press(seq):
 for c in seq:
  key(c)
  if screen=='Watched':key('.'*120)
def settle(c):
 key(c)
 for _ in range(6):
  time.sleep(.003);key('.'*60)
  if 'Screen ' in state or 'Selection ' in state or screen!='Watched':break
def cur():
 im=Image.frombytes('RGB',(720,400),Path('private/view.rgb').read_bytes())
 v=[im.getpixel((13,16*j+2))[0]for j in [12,14,16,18]]
 return v.index(max(v))
def nav(j):
 assert 'formation' in z[1],(state,z[0],z[1])
 k=cur();press(('d' if j>k else 'u')*abs(j-k));assert cur()==j
def remaining():
 v=state.split('|')[-1].split()[0]
 return int(v) if v.isdigit() else 0
def readlive():
 press('sa')
 if 'Age' not in z[1]:press('i')
 cards=[]
 for i in range(1,12):
  if i>1:press('d')
  cards.append([z[1][2:18].strip(),z[17][18:31].strip(),z[7][13:29].split('■')[0].strip(),z[13][18:35],z[14][18:35],z[15][18:35],z[16][18:35],z[17][34]])
 press('x');return cards
def repair(other,reason):
 global opp
 mine=z[:];opp=other;cards=readlive();changes=[]
 if len(set(slots()[:11]))==11 and '' not in slots()[:11] and all(target(mine,i)==cards[i-1][0] for i in range(1,12)) and all(x[73]in symbols for x in other[1:12]+mine[1:12]):
  mapping,_,gaps=plan(mine,other)
  for scorer,count in scorers.items():
   if count<2:continue
   at=next((i for i,j in mapping.items() if target(other,j)[2:]==scorer),None)
   if at:
    best=max(mapping,key=lambda i:int(person(target(mine,i))['marking']))
    if best!=at:
     note('Reassign repeat scorer '+scorer,'Swap with strongest visible marker. Check the displaced assignment.')
     mapping[best],mapping[at]=mapping[at],mapping[best]
  for i in range(2,12):
   if mine[i][73]=='S':continue
   goal=target(other,mapping[i])[2:] if i in mapping else 'Protect zone'
   if not goal or cards[i-1][1]==goal:continue
   press('sa'+'d'*(i-1)+'tadddd')
   for j in range(14):
    if z[17][18:31].strip()==goal and z[17][34]=='P':break
    press('e')
   changes.append([cards[i-1][0],cards[i-1][1],goal,z[17][18:35]])
   if len(changes)==1:snap('repair')
   press('xx')
 log('checks',left=remaining(),reason=reason,prior=cards,requests=changes,verified=readlive() if changes else cards,opponent=[target(other,i) for i in range(1,12)],their=tactics(other),ours=tactics(mine))
 if changes:note(f'{remaining()} left • repair '+str(len(changes))+' assignments',str(changes))
def stats(tag):
 frame=snap(tag);home='CRYSTAL' in z[1];r={}
 for i,k in enumerate(['corners','free','penalties','shots','onTarget','saves','fouls','bookings','red'],8):
  pair=[numeric(z[i][34:38]),numeric(z[i][54:58])]
  r[k]=pair if home else pair[::-1]
 log('stats',frame=frame,left=remaining(),score=score(z),**r)
 return r
def bench(reason):
 global pending,opp,stops
 left=remaining();stops+=1;team=z[:]
 assert 'Crystal' in z[0],z[0]
 nav(0);press('e');other=z[:];snap('rival');press('e')
 if 'formation' not in z[1]:return
 nav(2)
 assert 'Crystal' in z[0]
 if 'formation' not in z[1]:return
 now=tactics(z);edits=[]
 chasing=old[0]<old[1];protect=old[0]>old[1] and left<28
 if pending or 'Notice' in reason or any('injur' in line.lower() for line in z):
  press('s');seq=slots()
  if 'MAKE SUB' in z[-1] and (pending or 'injur' in reason.lower()):
   if pending and pending[0] in seq[:11] and pending[1] in seq[11:]:
    i,j=map(seq.index,pending)
   else:
    i=10;j=11
   note(f'{left} left • swap {seq[i]} for {seq[j]}','Confirmed opportunity. Fresh legs and a chance to restore coverage.')
   press('a'+'d'*i+'e'+'d'*(j-i)+'e');snap('sub')
   pending=None
  press('x')
 if left<76 and left>5 and not pending and 'Remaining subs 0' not in z[9] and not used and (friendly or left<=32):
  if 'formation' not in z[1]:return
  seq=slots();new=next((x for x in seq[11:14] if x and x not in original and person(x)['role']!='goalkeeper' and ((person(x)['role'] in ['sweeper','right back','left back','centre back','defensive midfield'])==protect)),None)
  if new:
   match=[x for x in seq[:11] if x and person(x)['role']==person(new)['role']]
   if match and (friendly or abs(old[0]-old[1])>=2 or skill(person(new))>=skill(person(match[0]))-8):
    pending=(match[0],new);used.add(new);note(f'{left} left • request '+new,'Like for like with '+match[0]+' before the next stoppage. Hold the remaining cover.')
    press('sa'+'d'*seq.index(match[0]))
    if 'REQUEST SUB' in z[-1]:press('e');snap('request')
    else:pending=None
    press('x')
 drought=lastchance-left>=24 and not protect
 if drought:note('No recent attempt observed',f'{lastchance-left} clock units since last sampled Palace attempt or kickoff. A missed commentary line is possible. Review service even if we scored early.')
 if chasing or drought or (left<=50 and not protect and not old[0]):
  if now[0]!='push forward':edits.append(0)
  if (left<=50 or drought) and not flipped and not (old[0]>old[1] and left<45):edits.append(2);flipped.add(2)
  if left<23 and now[4]=='half pitch':edits.append(4)
 if protect and now[0]=='push forward':edits.append(0)
 if protect and left<=18 and now[6]=='offside trap':edits.append(6)
 if drought and left<55 and now[4]=='half pitch' and 4 not in edits:edits.append(4)
 if edits:
  note(f'{left} left at '+fmt(old)+' • change rows '+str([x+1 for x in edits]),'Protect lead with less advance.' if protect else 'Chasing or still scoreless. Change the supply route if the opening plan has stalled.')
  nav(3);press('e')
  for j in edits:press('a'+'d'*j+'e')
  press('x');snap('adjust')
 else:note(f'{left} left at '+fmt(old)+' • hold team switches',reason+' • Check markers first and avoid disrupting the rest of the side.')
 log('stops',left=left,score=old,reason=reason,before=now,edits=edits,after=tactics(z),subs=z[9][:19],xi=slots())
 repair(other,reason)
 for _ in range(3):
  if 'formation' in z[1]:break
  press('x')
 nav(2);snap('bench');settle('e')
def reset_match():
 global used,flipped,old,pending,stops,original,seen,thresholds,last_event,lastchance,scorers
 used=set();flipped=set();old=(0,0);pending=None;stops=0;original=slots()[:11];seen=set();thresholds=[68,37,18];last_event='';lastchance=91;scorers=collections.Counter()
def watch():
 global ht,ft,old,last_event,lastchance
 event=''
 for j in range(16000):
  if 'Order ' in state:
   penalty_order();continue
  if screen=='MatchSelection' or 'Selection ' in state:
   snap('duty');log('duties',task=z[1].strip(),left=remaining(),choice='confirm highlighted captain' if 'CAPTAIN' in z[1] else 'keep existing')
   settle('e' if 'CAPTAIN' in z[1] else 'x');continue
  if screen!='Watched':
   if screen=='TeamScreen':return
   finish();return
  if 'Notice ' in state:
   snap('notice');event='Notice '+z[-1].strip();settle('e');continue
  if 'Screen ' in state:
   key('.'*240)
   if 'formation' in z[1]:
    try:bench(event or 'Game stop')
    except AssertionError:
     if 'R-result' not in z[-1]:raise
     note('Resume observation','Menu returned to play while navigating. Do not assume changes.')
    event='';continue
   key('.'*100);continue
  if 'Statistics(' in state:
   if 'Shots' not in z[11]:key('.'*50);continue
   if ht is None and remaining()>0:ht=score(z);snap('Interval')
   stats('statistics');settle('s');continue
  if 'Result ' in state or '"Result"' in state:
   if 'CRYSTAL' in z[1]+z[3]:
    ft=score(z);snap('Result');settle('x');continue
  if 'SUBSTITUTION' in z[-1]:
   snap('replacement');event=z[-1].strip();settle('s');continue
  if 'R-result' not in z[-1]:
   if 'press any key' in z[-1]:snap('message');settle('s');continue
   key('.'*30);continue
  left=remaining();sc=score(z)
  if sc!=old:
   if sc[1]>old[1] and 'GOAL' in z[3]:
    scorer=z[3].split('by ')[-1].strip(' │')
    scorers[scorer]+=1
   event='Score '+fmt(sc);old=sc;snap('goal')
  current=z[3][41:78].strip()
  if current!=last_event:
   last_event=current
   if any(x in current.lower() for x in ('shot from','header from','volley from','goal **** by')) and any(x[2:] in current for x in original if x):lastchance=left
   if current:log('events',left=left,score=old,text=current)
   if any(x in current for x in ['BOOKED','INJURED','SENT OFF']):event=current
  if thresholds and left<=thresholds[0]:
   thresholds.pop(0);event=event or 'Scheduled review'
  if event and left>2 and stops<12:
   snap('pitch');settle('e');continue
  key('.'*980)
 raise RuntimeError(state)
def play():
 roster()
 for p in list(L):
  if p['role']=='striker' and p['natural']=='centre forward':
   point(p['name']);key('c','restore');back();roster();note('Reset '+p['name'], 'Two-striker position persisted. Restore natural centre forward before scoring new alternatives.')
 recruit()
 if not Z[13][2:17].strip(' -'):
  go(15)
  if '√' in z[7]:key('ae','unwatch')
  back()
  note('No Palace match','Monitor wages, trials and commitments.');start();finish();return
 go(15)
 if '√' not in z[7]:key('ae','watch')
 back()
 assert scanclub()
 candidates();switches();start()
 assert screen=='TeamScreen'
 setup();reset_match();key('e');watch()
def business():
 while screen=='Asked':
  a=ask();who=z[1][2:18].strip()
  if a=='TenWeeks':
   p=person(who)
   if p['retiring'] or p['deal']=='listed' or who in ['L Sine','H Whitehead','A Baker','E Barrett']:note('Decline '+who,'Surplus behind younger alternatives or senior upgrades.');key('n')
   else:
    years=1 if p['retiring'] or p['age']>=33 else 2 if p['age']>=29 else 3
    note('Retain '+who+' for '+str(years)+' years',f"At {skill(p)} cells in {p['role']} prefer continuity to replacing with limited funds.")
    key('y');step('a'+'r'*(years-1));snap('terms');step('eeeee');snap('decision')
    print(who,z[-1])
    if 'ACCEPTED' not in z[-1]:return
    key('s')
  elif a=='Trial':
   if 'enough' not in z[-1]:return
   for _ in range(5):
    if ask()!='Trial':break
    key('s');key('r','counter');key('e')
   if ask()=='Trial':key('sx')
  elif a=='Offer':
   price=numeric(z[11][55:]);p=person(who)
   limit={'H Lynch':182000,'E Barrett':74000}.get(who)
   if not limit:
    if p['deal']=='listed':limit=0
    elif p['age']<=20 and skill(p)>=48 and price<1.6*p['value']:
     note('Retain prospect '+who,f"£{price} against £{p['value']} displayed. {skill(p)} cells at {p['age']}, protect succession.");key('n');finish();continue
    elif p['name'] in ['J Salako','C Weller',"J O'Neill",'N Martyn','D Gordon','R Newman','M Kanerva','C Armstrong','R Pitcher'] and price<1.6*p['value']:
     note('Reject '+who,f"£{price} from {z[3][59:75]} against £{p['value']} displayed. No proven successor within the fee. Protect the promoted spine.");key('n');finish();continue
    else:return
   note(('Sell 'if price>=limit else 'Refuse for ')+who,f'{z[3][57:75]} offers £{price} vs £{limit} floor for surplus cover.')
   key('y' if price>=limit else 'n')
  elif a=='Contract' and person(who)['retiring']:
   note('Let '+who+' run down his contract','Due to retire, reserve the wage and slot.');key('x')
  else:return
  finish()
def batch(end):
 business()
 while screen=='Main' and n<=end:
  if n%4==1:
   markets();go(6);snap('table');back()
   note('Review league and both markets',Z[0].split('Row')[0]+' • Keep the renewal reserve. Check for a centre back, keeper succession and forward depth.')
  play();business()
def penalty_order():
 for _ in range(10):
  if 'PENALTY SHOOT' in z[-1]:break
  key('.'*240)
 assert 'PENALTY SHOOT' in z[-1]
 snap('penalties')
 order=sorted(range(11),key=lambda j:-int(person(slots()[j])['penalties']))
 note('Shootout order','Descending penalty bars from current XI. '+str([slots()[j] for j in order]))
 for j in order:
  if 'Order ' not in state:break
  press('a'+'d'*j+'e')
 snap('shootout')

def shortlist(posts,ceiling,age=22):
 """Score only the displayed bars, using the same four columns as selection."""
 for i,v in enumerate(found):
  if v[1]>age or v[3]>ceiling or v[2] not in posts:continue
  key('a'+'d'*i);key('i')
  im=Image.frombytes('RGB',(720,400),Path('private/view.rgb').read_bytes())
  bars=[sum(im.getpixel((9*j+1,16*r+1))[0]>50 for j in range(21,53)) for r in range(1,23)]
  quality=skill(dict(role=v[2],**{str(k):a for k,a in enumerate(bars)}))
  if quality>=46:snap('candidate'+str(i))
  log('shortlist',index=i,name=v[0],age=v[1],role=v[2],price=v[3],wage=v[4],bars=bars,cells=quality)
  if quality>=46:print(i,v[:5],quality)
  key('i')
def bid(index,ceiling):
 price=found[index][3]
 assert price<=ceiling
 key('a'+'d'*index+'e','target')
 if 'ESC-GIVE' not in z[-1]:return
 while True:
  key('e','bid')
  if 'REFUSED' not in z[-1] or price+10000>ceiling:break
  steps=min(max(1,price//70000),(ceiling-price)//10000)
  key('p'*steps);price+=10000*steps
 print(price,z[9],z[15],z[-1])

def listbars(side):
 go(3);key('ra' if side=='foreign' else 'a')
 if 'Age' not in z[1]:key('i')
 for j,x in enumerate(lists[side]):
  if j:key('d')
  if x[3]>500000 or 24<=x[1]<=29:continue
  assert x[0] in z[1]
  key('i')
  im=Image.frombytes('RGB',(720,400),Path('private/view.rgb').read_bytes())
  bars=[sum(im.getpixel((9*j+1,16*r+1))[0]>50 for j in range(21,53)) for r in range(1,23)]
  quality=skill(dict(role=x[2],**{str(k):a for k,a in enumerate(bars)}))
  if quality>=70:snap(side+str(j))
  log('listed',source=side,index=j,name=x[0],age=x[1],role=x[2],price=x[3],wage=x[4],bars=bars,cells=quality)
  key('i')
 back()
