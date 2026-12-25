"""Build a Sculta room from parts/*.sculta and check it. Reports EVERY faulty statement in one run.
  python -I build_sculta.py ROOM SPEC --sculta node_modules/sculta-3d
Files join in name order; 00_common.sculta is shared. room.sculta and final.glb are written only when everything passes."""
import sys,subprocess,tempfile,os,re
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
H=Path(__file__).resolve().parent
import argparse
ap=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument('room',help='folder that holds parts/');ap.add_argument('spec',help='sizes, see check_glb.py')
ap.add_argument('--sculta',default=os.environ.get('SCULTA_PACKAGE'),help='folder of the sculta-3d npm package (or set SCULTA_PACKAGE)')
A=ap.parse_args()
if not A.sculta or not (Path(A.sculta)/'bin/sculta.mjs').exists(): sys.exit('Give --sculta <folder of the sculta-3d npm package>')
P=Path(A.sculta).resolve();D=Path(A.room).resolve();SPEC=Path(A.spec).resolve()
files=sorted((D/'parts').glob('*.sculta'))
if not files: sys.exit('No parts')
def run(*a): return subprocess.run(a,encoding='utf-8',errors='replace',capture_output=True)
def statements(p):
    """(part, first line, text) per statement: open brackets and lines starting with | continue it."""
    out=[];cur=[];first=0;depth=0
    for n,l in enumerate(p.read_text(encoding='utf-8-sig').splitlines(),1):
        l=re.sub(r'\baxis\s*=\s*([xyz])\b','axis="\\1"',l)      # bare axis breaks when a variable has that name
        code=re.sub(r'"[^"]*"','',l).split('#')[0]
        if cur and depth<=0 and code.strip() and not code.lstrip().startswith('|'): out.append((p.stem,first,'\n'.join(cur)));cur=[];depth=0
        if not cur: first=n
        if code.strip() or cur: cur.append(l)
        depth+=sum(code.count(c) for c in '([{')-sum(code.count(c) for c in ')]}')
    if cur: out.append((p.stem,first,'\n'.join(cur)))
    return out
S=[statements(p) for p in files]
common=S[0] if files[0].stem.startswith('00') else []
rest=S[1:] if common else S
def name(t):
    m=re.match(r'\s*(?:def\s+)?(\w+)',t);return m[1] if m else ''
def build(T,tag,st):
    f=T/(tag+'.sculta');g=T/(tag+'.glb')
    f.write_text('\n'.join(x[2] for x in st)+'\n',encoding='utf-8',newline='\n')
    r=run('node','--permission','--allow-fs-read='+P.as_posix(),'--allow-fs-read='+T.as_posix(),'--allow-fs-write='+T.as_posix(),P/'bin/sculta.mjs','eval','--strict','--scene','--out',g,f)
    w=re.search(r"line (\d+): '\w+' holds a list",(r.stderr or '')+(r.stdout or ''))
    if w: return f'ERR: line {w[1]}: a bare list is not exported; end it with a pipe, e.g. | mat(...)'
    return None if r.returncode==0 and g.exists() else (r.stderr or r.stdout or 'ERR: no GLB').split('; accepted:')[0].strip()
def probe(T,tag,st):
    st=list(st);bad=[];gone=set()
    for _ in range(25):
        e=build(T,tag,st)
        if e is None: break
        m=re.search(r'line (\d+)',e)
        if not m:
            if 'accepted' in e or st==common or not any(x[0]!='00_common' for x in st): break
            bad.append((tag,0,'',e));break
        n=int(m[1]);k=0
        for k,x in enumerate(st):
            c=x[2].count('\n')+1
            if n<=c: break
            n-=c
        x=st.pop(k)
        if not any(re.search(r'\b%s\b'%re.escape(g),x[2]) for g in gone): bad.append((x[0],x[1]+n-1,x[2],e))
        if name(x[2]): gone.add(name(x[2]))
    return bad,st
with tempfile.TemporaryDirectory(dir=D) as stage:
    T=Path(stage);whole=[x for s in S for x in s]
    e=build(T,'room',whole);bad=[]
    if e:
        with ThreadPoolExecutor(4) as ex: R=list(ex.map(lambda s:probe(T,s[0][0],common+s),[s for s in rest if s]))
        seen={}
        for b,_ in R:
            for x in b: seen.setdefault(x[:2],x)
        bad=sorted(seen.values())
        if not bad: bad=[('room',0,'',e)]
        print(len(bad),'FAULTY STATEMENTS (all of them; fix every one in one turn):')
        for part,ln,t,m in bad: print(f'{part}.sculta:{ln}: '+re.sub(r'^ERR: (line \d+: )?','',m)[:330]+'\n   | '+' '.join(t.split())[:170])
        drop={x[:2] for x in bad}
        keep=[x for x in whole if not any(x[0]==p and x[1]<=l<=x[1]+x[2].count('\n') for p,l in drop)]
        _,keep=probe(T,'room',keep)
        if not (T/'room.glb').exists(): sys.exit('RESULT NOT PASSED')
        print('Sizes without those statements:')
    c=run(sys.executable,'-I',H/'check_glb.py',T/'room.glb',SPEC)
    if c.returncode: sys.exit(c.stderr[-500:])
    out=c.stdout.splitlines()
    print('\n'.join(l for l in out if 'PASS off' not in l and not (bad and 'RESULT' in l)))
    if bad or 'RESULT ALL PASS' not in out: sys.exit('RESULT NOT PASSED')
    os.replace(T/'room.sculta',D/'room.sculta');os.replace(T/'room.glb',D/'final.glb')
