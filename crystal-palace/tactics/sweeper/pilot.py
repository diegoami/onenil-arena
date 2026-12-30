"""Run a pre-kickoff rehearsal on a disposable copy. No match is started."""
from pathlib import Path
import tempfile, os, sys, shutil, hashlib

here = Path(__file__).resolve().parent
base = here.parents[1]
src = base/'season6/manager'
workspace = tempfile.TemporaryDirectory()
os.chdir(workspace.name)
shutil.copytree(base/'private/six','private/six')
Path('private/sixth').mkdir()
sys.path.insert(0,str(src))
exec((src/'play.py').read_text(),globals())
exec((src/'coach.py').read_text(),globals())
try:
    assert hashlib.sha256(game.read_bytes()).hexdigest() == '32821c5acf0c9863f3417742e69e5f0f78865dc593a818122d9273519f2e50a8'
    from policy import formation, verify
    shape=sys.argv[1]
    if shape not in ('532','541','auto'): raise ValueError(shape)
    shots=data=Path(workspace.name)/'frames'
    shots.mkdir()
    key()
    roster()
    assert 'Derry' in Z[13] and scanclub()
    chosen=formation(row[73] for row in scout[1:12])
    if shape=='auto': shape=chosen
    names=['Martyn','Townsley','Kanerva','Callaway','Gordon','Pitcher',"O'Neill",'Forrai','Jackson','Armstrong']
    lineup(names+["O'Driscoll" if shape=='532' else 'Fletcher','Baker','A Patterson','Weller'])
    original_note=note
    def note(action,reason):
        original_note(action,reason.replace("both forwards","the scoring outlet(s)").replace("Full pressure or stand ground favours bypassing the first line even against a deep block.", "Bypass full pressure or a high line."))
    switches()
    start()
    assert screen=='TeamScreen',state
    idx=next(i for i in range(1,12) if 'Townsley' in z[i])
    step('sa'+'d'*(idx-1)+'vx')
    assert z[2][73]=='S',z[2]
    setup()
    board=z[:]
    mapping,_,gaps=plan(board,opp)
    assert '-'.join(shape) in board[1]
    step('sadta')
    snap('sweeper')
    step('xx')
    assert screen=="TeamScreen" and board[1:12]==z[1:12]
    ready=verify(board,panels(),opp,mapping,gaps)
    log('verification',shape=shape,selected=chosen,free_of_gaps=ready,gaps=gaps)
    print(shape,chosen,ready,gaps)
    shutil.copytree(shots,here/shape,dirs_exist_ok=True)
finally:
    s.terminate()
    s.wait()
