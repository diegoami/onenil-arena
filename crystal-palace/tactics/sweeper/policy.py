"""Decisions at the team screen. Never authorize restart on an unverified repair."""
def formation(opponents):
    return '541' if sum(role not in ('G','S','C') for role in opponents)>7 else '532'


def intervention(active, reserve, event, subs, chasing=False):
    """active and reserve contain available names and roles only, best cover first."""
    if 'S' in active.values():
        return 'retain', next(k for k,v in active.items() if v=='S')
    if event=='injury' and subs>0:
        for name,role in reserve.items():
            if role=='S':
                return 'replace injured player', name
    # Never substitute a red card. Immediately cover from the remaining side.
    for role in 'CDbBÇmMFwW¢$':
        for name,r in active.items():
            if r==role:
                return 'reposition', name
    return 'stop', None


def verify(lines, cards, opponents, mapping, gaps):
    """Full XI kickoff gate for the pilot, including readback of personal instructions."""
    roles=''.join(row[73] for row in lines[1:12])
    valid={j for j in range(2,12) if opponents[j][73] not in 'GSC'}
    if 'man to man' not in lines[22] or len(cards)!=11 or roles[:6]!='GSCCbB':
        raise ValueError('Check team instructions or defensive personnel')
    if roles.count('S')!=1 or cards[1]['mark'] or 'stay back' not in cards[1]['settings'][0]:
        raise ValueError('Sweeper not free and staying back')
    if set(mapping.values()) | set(gaps) != valid or len(mapping)!=len(set(mapping.values())) or set(mapping.values()) & set(gaps):
        raise ValueError('Missing, duplicate or ineligible target')
    for i,card in enumerate(cards,1):
        if card['name']!=lines[i][59:72].strip():
            raise ValueError('Roster changed')
        if i<=2:
            continue
        if roles[i-1] in '¢$' and i in mapping:
            raise ValueError('Forward assigned')
        expected=opponents[mapping[i]][61:72].strip() if i in mapping else 'Protect zone'
        if not card['personal'] or card['mark'][:13].strip()!=expected:
            raise ValueError((card,expected))
    return not gaps
