"""Recompute the automatic marking forecast from public kickoff screens. Python 3."""
symbols = 'GSCbBDÇmMFwW¢$'
roles = 'GK SW CB LB RB DM CM LM RM FM LW RW CF ST'.split()
# Marker preferences by target role, in four passes. See README for the table source.
prefs = [(), (9,13,12,11), (12,13,9,10), (11,8,13,9), (10,7,13,9),
         (6,9,7,8), (5,6,8,7), (4,8,11,5), (3,7,10,5), (2,5,4,3),
         (4,2,5,8), (3,2,5,7), (2,3,4,5), (2,4,3,5)]
def automatic(own, opp):
    pairs = {}
    for band in ((12,13),(9,10,11),(5,6,7,8),(1,),(2,3,4)):
        for rank in range(4):
            for j in range(11,1,-1):
                if opp[j] not in band or j in pairs.values():
                    continue
                for i in range(2,12):
                    if i not in pairs and own[i] == prefs[opp[j]][rank]:
                        pairs[i] = j
                        break
    return pairs

def load_side(lines):
    assert lines[1][73]=='G'
    return {i:symbols.index(lines[i][73]) for i in range(2,12)}

def name(lines,i):
    return lines[i][59:72].strip()

