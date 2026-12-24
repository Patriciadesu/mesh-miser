"""Join parts/*.py, build in Blender, export a GLB and check it. Lists EVERY fault in one run.
  python -I build_blender.py ROOM SPEC --blender path/to/blender
Files join in name order in one namespace. build.py, final.blend and final.glb are written only when everything passes."""
import sys,subprocess,tempfile,os,shutil
from pathlib import Path
H=Path(__file__).resolve().parent
import argparse
ap=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument('room',help='folder that holds parts/');ap.add_argument('spec',help='sizes, see check_glb.py')
ap.add_argument('--blender',default=os.environ.get('BLENDER') or shutil.which('blender'),help='Blender program (or set BLENDER)')
A=ap.parse_args()
if not A.blender: sys.exit('Give --blender <path to the Blender program>')
BL=A.blender;SPEC=str(Path(A.spec).resolve())
PRE="import bpy,os\nbpy.ops.wm.read_factory_settings(use_empty=True)\n"
POST="""
_o=os.path.dirname(os.path.abspath(__file__))
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(_o,'final.blend'),compress=True)
bpy.ops.export_scene.gltf(filepath=os.path.join(_o,'final.glb'),export_format='GLB',export_apply=True)
"""
PROBE="""
import ast,traceback,sys,re
G={'__name__':'__main__','__file__':__file__};bad=[];gone=set()
for part in PARTS:
    src=open(part,encoding='utf-8-sig').read();n=os.path.basename(part)
    try: tree=ast.parse(src,part)
    except SyntaxError as e: bad.append((n,e.lineno,'SyntaxError: '+str(e.msg),(e.text or '').strip()));continue
    for st in tree.body:
        try: exec(compile(ast.Module([st],[]),part,'exec'),G)
        except Exception as e:
            names={x.id for x in ast.walk(st) if isinstance(x,ast.Name)}|{getattr(st,'name','')}
            hit=names&gone; gone|={x.id for x in ast.walk(st) if isinstance(x,ast.Name) and isinstance(x.ctx,ast.Store)}
            if hit and isinstance(e,NameError): continue
            tb=[f for f in traceback.extract_tb(e.__traceback__) if f.filename.endswith('.py') and 'parts' in f.filename]
            where=' < '.join('%s:%d'%(os.path.basename(f.filename),f.lineno) for f in tb[::-1][:3])
            ln=(tb[-1].lineno if tb else st.lineno);fn=tb[-1].filename if tb else part
            bad.append((n,where,type(e).__name__+': '+str(e)[:260],open(fn,encoding='utf-8-sig').read().splitlines()[ln-1].strip()[:170]))
print('PROBE',len(bad),'FAULTS (all of them; fix every one in one turn):')
for b in bad: print('PROBE %s [%s] %s'%(b[0],b[1],b[2]));print('PROBE    | '+b[3])
"""
D=Path(A.room).resolve()
parts=sorted((D/'parts').glob('*.py'))
if not parts: sys.exit('No parts')
lines=PRE.splitlines(); ranges=[]
for p in parts:
    d=p.read_text(encoding='utf-8-sig').rstrip().splitlines()
    ranges.append((len(lines)+1,p.stem)); lines+=d
lines+=POST.splitlines()
def run(*a,**k): return subprocess.run(a,encoding='utf-8',errors='replace',capture_output=True,**k)
with tempfile.TemporaryDirectory(dir=D) as stage:
    T=Path(stage); f=T/'build.py'; g=T/'final.glb'
    f.write_text('\n'.join(lines)+'\n',encoding='utf-8',newline='\n')
    r=run(BL,'-b','-t','4','--factory-startup','--python-exit-code','1','--python',str(f),timeout=600)
    if r.returncode or not g.exists():
        q=T/'probe.py';q.write_text(PRE+'PARTS='+repr([str(p) for p in parts])+PROBE+POST,encoding='utf-8')
        x=run(BL,'-b','-t','4','--factory-startup','--python-exit-code','1','--python',str(q),timeout=600)
        t=[l[6:] for l in x.stdout.splitlines() if l.startswith('PROBE ')]
        print('\n'.join(t) or (r.stdout+r.stderr)[-1200:])
        if g.exists() and t and not t[0].startswith('0 '):
            c=run(sys.executable,'-I',str(H/'check_glb.py'),str(g),SPEC);print('Sizes without those statements:')
            print('\n'.join(l for l in c.stdout.splitlines() if 'PASS off' not in l and 'RESULT' not in l),flush=True)
        sys.exit('RESULT NOT PASSED')
    c=run(sys.executable,'-I',str(H/'check_glb.py'),str(g),SPEC)
    if c.returncode: sys.exit(c.stderr[-500:])
    print('\n'.join(l for l in c.stdout.splitlines() if 'PASS off' not in l))
    if 'RESULT ALL PASS' not in c.stdout.splitlines(): sys.exit(1)
    for n in ('build.py','final.blend','final.glb'): os.replace(T/n,D/n)
