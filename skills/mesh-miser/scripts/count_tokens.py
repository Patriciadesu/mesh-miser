"""Tokens, requests and time of AI helpers from Claude Code logs:  python -I count_tokens.py name=log.jsonl [name=log.jsonl ...]
Helper logs are in ~/.claude/projects/<project>/<session>/subagents/. Totals are not a price: cached tokens cost less."""
import json,re,sys,datetime as dt
A=[a.split('=',1) for a in sys.argv[1:]]
out=[]
for n,i in A:
    m={};ts=[];mod=set();use={};iv=[];comp=0;tools=[];runs=0;pics=0
    for l in open(i,encoding='utf-8'):
        d=json.loads(l);t=None
        if d.get('timestamp'): t=dt.datetime.fromisoformat(d['timestamp'].replace('Z','+00:00')).timestamp();ts.append(t)
        if d.get('isCompactSummary') or d.get('subtype')=='compact_boundary': comp+=1
        g=d.get('message') or {};c=g.get('content')
        for x in c if isinstance(c,list) else []:
            if x.get('type')=='tool_use' and t:
                use[x['id']]=t;tools.append(x['name']);s=json.dumps(x['input'])
                runs+=bool(re.search(r'(build_sculta|(make|build)_blender)\.py',s)) and x['name'] in ('Bash','PowerShell')
                pics+=x['name']=='Read' and s.rstrip('"}').endswith(('.png','.jpg'))
            if x.get('type')=='tool_result' and t and x['tool_use_id'] in use: iv.append((use[x['tool_use_id']],t))
        if d.get('type')=='assistant' and g.get('usage'):
            u=g['usage'];mod.add(g.get('model'));o=m.get(g['id'],(0,)*4)
            m[g['id']]=tuple(max(a,b or 0) for a,b in zip(o,(u.get('output_tokens'),u.get('input_tokens'),u.get('cache_creation_input_tokens'),u.get('cache_read_input_tokens'))))
    iv.sort();tool=0;e=0
    for a,b in iv:
        if b>e: tool+=b-max(a,e);e=b
    s=[sum(x[k] for x in m.values()) for k in range(4)];w=max(ts)-min(ts)
    out.append(dict(key=n,model='/'.join(sorted(mod)),seconds=round(w),tool=round(tool),requests=len(m),output=s[0],cached=s[3],input=s[1]+s[2]+s[3],total=sum(s),builds=runs,pictures=pics,compact=comp,calls={k:tools.count(k) for k in sorted(set(tools))}))
print(json.dumps(out,indent=1))
