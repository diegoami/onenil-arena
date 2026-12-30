"""Load in the supervised run.py console with exec((src/'campaign.py').read_text())."""
def market7(ages=(0,1),posts=(0,1,2,12,13),prices=(0,1),lists_too=True):
    if lists_too:
        markets()
    go(4)
    want=set(prices)|{8+j for j in posts}|{22+j for j in ages}
    cells=[z[i][25] for i in range(5,20,2)]+[z[i][48] for i in range(5,19)]+[z[i][60] for i in range(5,16,2)]
    assert set(cells)<={'√','x'},cells
    filters([i for i,c in enumerate(cells) if (c=='√')!=(i in want)])
    globals()['found']=[]
    search()

def cycle(end):
    while n<=end and screen=='Main':
        print('START',n,Z[0][:36],Z[13][:19],flush=True)
        go(6)
        snap('table')
        back()
        if n%4==1:
            market7()
            back()
        before=n
        if prepare():
            key('e')
            watch()
        else:
            start()
            finish()
        assert n==before+1
        print('DONE',n-1,ft,Z[0][:45],len(L),flush=True)

def refresh():
    exec('def key('+ (src/'desktop.py').read_text().split('def key(',1)[1],globals())
    exec('def recruit('+ (src/'run.py').read_text().split('def recruit(',1)[1].split('def manage(')[0],globals())

from decisions import select as evaluated_selection
def creative(pool,book,shape,friendly,reviews):
    picked,bench,decisions=evaluated_selection(pool,book,shape,friendly,reviews)
    # First four league fixtures yielded one goal. Keep the marking lanes,
    # add a stronger supplier on the right and a passer behind the forward.
    def replace(role,name,why):
        current=next((k for k,v in picked.items() if v==role),None)
        if not current or name in picked or name in bench or current in book['due']:
            return
        player=next((q for q in pool if q['name']==name),None)
        if not player or player['deal']=='listed' or player['availability']!='ok' or player['energy'] in tired:
            return
        if book['history'].get(name,{}).get('streak',0)>=4:
            return
        row=next(q for q in decisions if q['chosen']==current)
        picked.pop(current)
        picked[name]=role
        row.update(chosen=name,reason=why)
        note('Start '+name+' for '+current,why)
    replace('M','J Salako','Right midfield against the left back. Crossing 20 and short passing 16 to support the outlet.')
    replace('Ç','R Newman','Give the lone striker a supplier with space 17 and short passing 20.')
    return picked,bench,decisions

def renew():
    name=z[1][2:18].strip()
    p=person(name)
    if p['retiring'] or p['deal']=='listed':
        note('No extension for '+name,'Retiring or already listed. Preserve the replacement budget.')
        key('n')
    else:
        years=1 if p['age']>=32 else 2 if p['age']>=28 else 3
        note('Renew '+name,'Keep current cover for '+str(years)+' years. Inspect response and fee.')
        key('y')
        step('a'+'r'*(years-1))
        snap('terms')
        step('eeeee')
        snap('decision')
        if 'ACCEPTED' not in z[-1]:
            return
        key('s')
    finish()

def outlets(pool,book,shape,friendly,reviews):
    picked,bench,decisions=creative(pool,book,shape,friendly,reviews)
    # Keep a natural scorer ready when trailing. Midfield prospects get starts
    # through the development queue instead of being forced into a lone CF role.
    choices=[p for p in pool if p['name'] not in picked and p['role'] in ('striker','centre forward') and p['deal'] not in ('listed','on trial') and p['availability']=='ok' and p['energy'] not in tired]
    if not friendly and choices and bench[2] not in book['due']:
        player=max(choices,key=lambda p:(int(p['accuracy']),int(p['space'])))
        if bench[2]!=player['name']:
            note('Scoring reserve '+player['name'],'Prefer finishing and movement for a late chance after three league defeats.')
            bench[2]=player['name']
    return picked,bench,decisions
