"""Join parts/*.py, build in Blender, export a GLB, check it and draw one picture sheet. Lists EVERY fault in one run.
  python -I make_blender.py FOLDER --blender path/to/blender        FOLDER holds parts/*.py and spec.json
spec.json: item sizes (see check_glb.py), "_max_triangles" and "_views": up to 6 of [[camera],[target],fov] for sheet.jpg.
At most 3 builds: every turn of the maker reads the whole conversation again."""
import sys,subprocess,tempfile,os,shutil,json
from pathlib import Path
H=Path(__file__).resolve().parent
import argparse
ap=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument('room',help='folder that holds parts/ and spec.json');ap.add_argument('--max-builds',type=int,default=3)
ap.add_argument('--blender',default=os.environ.get('BLENDER') or shutil.which('blender'),help='Blender program (or set BLENDER)')
A=ap.parse_args()
if not A.blender: sys.exit('Give --blender <path to the Blender program>')
BL=A.blender;D=Path(A.room).resolve();full=json.loads((D/'spec.json').read_text(encoding='utf-8-sig'));VIEWS=full.pop('_views',[])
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
N=D/'builds.txt';n=int(N.read_text()) if N.exists() else 0
if n>=A.max_builds and (D/'final.glb').exists(): sys.exit('BUDGET USED: %d builds. final.glb is the last good build. Give your final answer now.'%n)
N.write_text(str(n+1));print('BUILD',n+1,'of',A.max_builds)
parts=sorted((D/'parts').glob('*.py'))
if not parts: sys.exit('No parts')
lines=PRE.splitlines(); ranges=[]
for p in parts:
    d=p.read_text(encoding='utf-8-sig').rstrip().splitlines()
    ranges.append((len(lines)+1,p.stem)); lines+=d
lines+=POST.splitlines()
def run(*a,**k): return subprocess.run(a,encoding='utf-8',errors='replace',capture_output=True,**k)
with tempfile.TemporaryDirectory(dir=D) as stage:
    T=Path(stage); f=T/'build.py'; g=T/'final.glb'; SPEC=str(T/'spec.json'); Path(SPEC).write_text(json.dumps(full))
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
    for q in ('build.py','final.blend','final.glb'):  # copy, not move: a moved file keeps the private rights of the temporary folder, and under ChatGPT's Windows sandbox the user could then not open it
        shutil.copyfile(T/q,D/(q+'.new'));os.replace(D/(q+'.new'),D/q)
    if VIEWS:
        (T/'v.json').write_text(json.dumps(VIEWS));x=run(BL,'-b','-t','4','--factory-startup','--python-exit-code','1','--python',str(H/'sheet.py'),'--',str(D/'final.glb'),str(T/'v.json'),str(D/'sheet.jpg'),timeout=600)
        print('SHEET '+str(D/'sheet.jpg') if x.returncode==0 else 'SHEET FAILED '+(x.stderr or x.stdout)[-400:])
