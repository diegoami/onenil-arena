"""Start the final Palace policy in a fresh directory, or build the two adapters alone."""
import os, shutil, subprocess, sys, code, json
from pathlib import Path
src=Path(__file__).resolve().parent
engine=Path(os.environ['ONENIL_ROOT']).resolve()
os.environ['ONENIL_ROOT']=str(engine)
build=Path('private/build').resolve()
os.environ['CARGO_TARGET_DIR']=str(Path(os.getenv('CARGO_TARGET_DIR',build/'target')).resolve())
bins=build/'src/bin'
bins.mkdir(exist_ok=True,parents=True)
for path in src.glob('*.rs'):
 shutil.copy(path,bins)
manifest='[package]\nname="pal"\nversion="0.1.0"\nedition="2021"\n[dependencies]\n'
for name,folder in [('desktop','desktop/faithful'),('campaign','campaign'),('season','season')]:
 manifest+='onenil-'+name+'={path='+json.dumps(str(engine/folder))+(',features=["software"]' if name=='desktop' else '')+'}\n'
(build/'Cargo.toml').write_text(manifest)
shutil.copy(src/'Cargo.lock',build)
subprocess.run(['cargo','build','--release','--manifest-path',str(build/'Cargo.toml')],check=True)
if sys.argv[1:]==['--build']:sys.exit()
if len(sys.argv)!=2:sys.exit('Supply the Palace save directory')
for folder in ['season6','private/six','private/sixth']:
 Path(folder).mkdir()
for folder in ['data','shots']:Path('season6',folder).mkdir()
for path in Path(sys.argv[1]).glob('Palace.*'):shutil.copy(path,'private/six')
shutil.copy(engine/'.cache/One-Nil96/ENGL-95.DAT','private/six')
shutil.copy('private/six/Palace.1-0','private/sixth/00.1-0')
sys.path.insert(0,str(src))
for file in ['play.py','coach.py']:exec(compile((src/file).read_text(),file,'exec'))
def opening():
 key();snap('start')
 roster()
 if 'Southampton' not in Z[13] or Z[0].split()[1]!='481352':
  raise ValueError('Different starting desk. Review personnel and limits before calling batch.')
 go(5);staff();markets();go(4);filters([0,2,14,18]);search();back()
 point('Townsley');key('c','restore');back();roster()
def report_state():
 print(n,state,*z,sep='\n')
def advance(end):
 try:batch(end)
 finally:report_state()
if __name__=='__main__':
 try:
  opening()
  advance(12)
 except Exception:traceback.print_exc()
 code.interact('Review the current desk or unresolved prompt. Use report_state() and advance(end_week).',local=globals())
