"""Check item names and sizes in a GLB:  python -I check_glb.py final.glb spec.json      (needs numpy)
spec.json: {"stove": {"box": [xmin,ymin,zmin,xmax,ymax,zmax], "tolerance": 0.12}, ...}  metres, Z up, null = not checked, default tolerance 0.06.
Optional "_max_triangles": 180000 sets a limit for the whole file.
An object belongs to the item with the longest name that its own name starts with; children inherit it."""
import sys,json,struct
import numpy as np
b=open(sys.argv[1],'rb').read(); n=struct.unpack('<I',b[12:16])[0]; J=json.loads(b[20:20+n]); B=b[28+n:]
spec=json.load(open(sys.argv[2],encoding='utf-8'));most=spec.pop('_max_triangles',None)
I={k:v['box'] for k,v in spec.items()};loose={k:v['tolerance'] for k,v in spec.items() if 'tolerance' in v}
def acc(i):
    a=J['accessors'][i];v=J['bufferViews'][a['bufferView']];o=v.get('byteOffset',0)+a.get('byteOffset',0);s=v.get('byteStride',12)
    return np.ndarray((a['count'],3),'<f4',B,o,(s,4)).astype(float)
def M(d):
    if 'matrix' in d: return np.array(d['matrix'],float).reshape(4,4).T
    m=np.eye(4);x,y,z,w=d.get('rotation',(0,0,0,1))
    R=np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]])
    m[:3,:3]=R*np.array(d.get('scale',(1,1,1)));m[:3,3]=d.get('translation',(0,0,0));return m
P={k:[] for k in I};T={k:0 for k in I};other=set();cnt=0
def item(s):
    c=[k for k in I if s.lower().startswith(k.lower())];return max(c,key=len) if c else None
def walk(i,m,own):
    global cnt
    d=J['nodes'][i];m=m@M(d);nm=d.get('name','');own=item(nm) or own
    if 'mesh' in d:
        cnt+=1
        if not own: other.add(nm)
        for p in J['meshes'][d['mesh']]['primitives']:
            v=acc(p['attributes']['POSITION']);v=v@m[:3,:3].T+m[:3,3]
            if own: P[own].append(np.c_[v[:,0],-v[:,2],v[:,1]]);T[own]+=(J['accessors'][p['indices']]['count'] if 'indices' in p else len(v))//3
for r in J['scenes'][J.get('scene',0)]['nodes']: walk(r,np.eye(4),None)
ok=not other
for k,e in I.items():
    if not P[k]: print('CHECK',k,'FAIL missing');ok=False;continue
    v=np.vstack(P[k]);g=[*v.min(0),*v.max(0)];d=max([abs(a-c) for a,c in zip(g,e) if c is not None] or [0]);t=loose.get(k,.06);ok&=bool(d<=t)
    print('CHECK',k,'PASS' if d<=t else 'FAIL','off %.3f (limit %.2f)'%(d,t),'box',[round(float(x),2) for x in g],'tris',T[k])
if other: print('names that match no item:',sorted(other)[:10])
print('INFO tris',sum(T.values()),'objects',cnt,'materials',len(J.get('materials',[])),'images',len(J.get('images',[])),'bytes',len(b))
if most and sum(T.values())>most: print('CHECK triangles FAIL over the limit of',most,'- largest items:',sorted(T,key=T.get)[-3:][::-1]);ok=False
print('RESULT','ALL PASS' if ok else 'NOT PASSED')
