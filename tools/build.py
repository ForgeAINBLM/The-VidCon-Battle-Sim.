import os
HERE=os.path.dirname(os.path.abspath(__file__))
import sys; sys.path.insert(0,HERE)
import json, runpy
g = runpy.run_path(os.path.join(HERE,'seed.py'))  # traf, rome (also writes old seeds.json; overwritten below)
import lib, b1, b2, b3, b4, e1, e2, e3, x_trafalgar, x_ottoman, x_waterloo, x_hastings
_all = [g['traf'], g['rome']] + lib.ENTRIES
_by = {}
for d in _all: _by[d['name']] = d  # later (expanded) versions replace earlier ones
ents = list(_by.values())
import terrain
missing=[]
for d in ents:
    if d['kind']=='battle':
        d['features']=terrain.T.get(d['name'],[])
        if d['name'] not in terrain.T: missing.append(d['name'])
print('no terrain:',missing)
import terr_fix
for d in ents:
    ov=terr_fix.OV.get(d['name'],{})
    for i,sc in enumerate(d['scenes']):
        for t in sc.get('territory',[]):
            regs=[n for n in t.get('partial',[]) if n in terr_fix.R]
            if regs:
                t['areas']=[terr_fix.R[n] for n in regs]; t['partial']=[n for n in t['partial'] if n not in terr_fix.R]
        if i in ov:
            sc['territory']=[dict(side=s,countries=list(full),partial=[],areas=[terr_fix.R[n] for n in regs]) for s,full,regs in ov[i]]
        left=[t for t in sc.get('territory',[]) if t.get('partial')]
        if left: print('STILL PARTIAL:',d['name'],i,[t['partial'] for t in left])

ids = {f['id'] for f in json.load(open(os.path.join(HERE,'..','public','world.json')))['features']}
def slug(s):
    import re, unicodedata
    s = unicodedata.normalize('NFD', s.lower()); s = ''.join(c for c in s if unicodedata.category(c) != 'Mn')
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')[:80]
out, problems = [], []
for d in ents:
    sid = {s['id'] for s in d['sides']}
    for i, sc in enumerate(d['scenes']):
        for t in sc.get('territory',[]):
            bad = [c for c in t.get('countries',[]) + t.get('partial',[]) if c not in ids]
            if bad: problems.append((d['name'], i, 'iso', bad))
        for u in sc.get('units',[]):
            if u['side'] not in sid: problems.append((d['name'], i, 'side', u['id']))
            if not (-85 < u['lat'] < 85 and -180 <= u['lon'] <= 180): problems.append((d['name'], i, 'coord', u['id']))
        for a in sc.get('arrows',[]):
            if a['side'] not in sid: problems.append((d['name'], i, 'arrowside', a['label']))
        if len(sc['caption'].split()) > 75: problems.append((d['name'], i, 'longcap', len(sc['caption'].split())))
    out.append(dict(id=slug(d['name']), name=d['name'], kind=d['kind'], aliases=d['aliases'], json=json.dumps(d, ensure_ascii=False, separators=(',', ':'))))
json.dump(out, open(os.path.join(HERE,'..','public','seeds.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
print(len(out), 'entries;', sum(e['kind'] == 'battle' for e in out), 'battles,', sum(e['kind'] == 'empire' for e in out), 'empires')
print('problems:', problems)
