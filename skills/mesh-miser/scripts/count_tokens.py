"""Tokens, requests and time of AI runs from Claude Code or ChatGPT (Codex) logs:  python -I count_tokens.py name=log.jsonl [name=log.jsonl ...]
Claude Code: ~/.claude/projects/ (helpers in <project>/<session>/subagents/). ChatGPT: ~/.codex/sessions/<year>/<month>/<day>/rollout-*.jsonl
 Totals are not a price: cached tokens cost less."""
import json,re,sys,datetime as dt
A=[a.split('=',1) for a in sys.argv[1:]]
out=[]
BUILD=r'(build_sculta|(make|build)_blender)\.py'
sec=lambda d:dt.datetime.fromisoformat(d['timestamp'].replace('Z','+00:00')).timestamp()
def busy(iv):
    tool=e=0
    for a,b in sorted(iv):
        if b>e: tool+=b-max(a,e);e=b
    return round(tool)
def codex(n,E):
    P=[(sec(e),e['type'],e.get('payload') or {}) for e in E if e.get('timestamp')];seen=[];use={};iv=[];tools=[];pics=0;cmd=[]
    for t,_,p in P:
        k=p.get('type')
        if k=='token_count' and p.get('info') and p['info']['total_token_usage'] not in seen: seen.append(p['info']['total_token_usage'])
        if k in('function_call','custom_tool_call'): use[p.get('call_id')]=t;tools.append(p.get('name'))
        if k in('function_call_output','custom_tool_call_output'):
            if isinstance(p.get('output'),list): pics+=sum(isinstance(x,dict) and x.get('type')=='input_image' for x in p['output'])
            if p.get('call_id') in use: iv.append((use[p['call_id']],t))
        i=p.get('item') or {}
        if k=='item_completed' and i.get('type')=='CommandExecution': cmd.append(json.dumps(i.get('command')))
    if not seen: sys.exit(n+': no token counts in this log')
    u=seen[-1];st=min([t for t,_,p in P if p.get('type')=='task_started'] or [P[0][0]])
    return dict(key=n,model='/'.join(sorted({p.get('model','') for _,k,p in P if k=='turn_context'})),seconds=round(P[-1][0]-st),tool=busy(iv),requests=len(seen),output=u['output_tokens'],cached=u['cached_input_tokens'],input=u['input_tokens'],total=u['total_tokens'],builds=sum(bool(re.search(BUILD,s)) for s in cmd),pictures=pics,compact=sum(k=='compacted' for _,k,_ in P),calls={k:tools.count(k) for k in sorted(set(tools))})
for n,i in A:
    E=[json.loads(l) for l in open(i,encoding='utf-8') if l.strip()]
    if any(e.get('type')=='session_meta' for e in E[:3]): out.append(codex(n,E));continue
    m={};ts=[];mod=set();use={};iv=[];comp=0;tools=[];runs=0;pics=0
    for d in E:
        t=None
        if d.get('timestamp'): t=sec(d);ts.append(t)
        if d.get('isCompactSummary') or d.get('subtype')=='compact_boundary': comp+=1
        g=d.get('message') or {};c=g.get('content')
        for x in c if isinstance(c,list) else []:
            if x.get('type')=='tool_use' and t:
                use[x['id']]=t;tools.append(x['name']);s=json.dumps(x['input'])
                runs+=bool(re.search(BUILD,s)) and x['name'] in ('Bash','PowerShell')
                pics+=x['name']=='Read' and s.rstrip('"}').endswith(('.png','.jpg'))
            if x.get('type')=='tool_result' and t and x['tool_use_id'] in use: iv.append((use[x['tool_use_id']],t))
        if d.get('type')=='assistant' and g.get('usage'):
            u=g['usage'];mod.add(g.get('model'));o=m.get(g['id'],(0,)*4)
            m[g['id']]=tuple(max(a,b or 0) for a,b in zip(o,(u.get('output_tokens'),u.get('input_tokens'),u.get('cache_creation_input_tokens'),u.get('cache_read_input_tokens'))))
    s=[sum(x[k] for x in m.values()) for k in range(4)];w=max(ts)-min(ts)
    out.append(dict(key=n,model='/'.join(sorted(mod)),seconds=round(w),tool=busy(iv),requests=len(m),output=s[0],cached=s[3],input=s[1]+s[2]+s[3],total=sum(s),builds=runs,pictures=pics,compact=comp,calls={k:tools.count(k) for k in sorted(set(tools))}))
print(json.dumps(out,indent=1))
