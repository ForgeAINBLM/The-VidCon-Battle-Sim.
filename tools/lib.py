"""Compact helpers for writing library entries."""
import json

def W(t): return dict(title=t.replace('_', ' ') + " — Wikipedia", url="https://en.wikipedia.org/wiki/" + t)
def BR(path, title): return dict(title=title + " — Britannica", url="https://www.britannica.com/" + path)

def S(id, name, leader, color, strength="", aim="", losses=""):
    return dict(id=id, name=name, leader=leader, color=color, strength=strength, aim=aim, losses=losses)

def Sc(clock, place, caption, facts, view, moves=None, arrows=(), cities=None, terr=None):
    return dict(clock=clock, place=place, caption=caption, facts=facts, view=view, moves=moves or {}, arrows=arrows, cities=cities, terr=terr)

def _u(u, st, emitted):
    d = dict(id=u, side=st[0], type=st[1], label=st[2], lat=st[3], lon=st[4], heading=st[5], strength=st[6])
    if len(st) > 7 and st[7] and u not in emitted:   # unit details (leader, men, fate) go out the first time it appears
        d['info'] = st[7]; emitted.add(u)
    return d

def I(leader="", men="", fate="", note=""):
    return {k: v for k, v in dict(leader=leader, men=men, fate=fate, note=note).items() if v}

def _build(kind, name, aliases, subtitle, date, context, sides, units, scenes, key_facts, outcome, legacy, sources, terrain="", weather=""):
    state = {k: list(v) for k, v in units.items()}  # id -> [side,type,label,lat,lon,hd,s]
    order = list(units.keys())
    cities = []
    out = []
    emitted = set()
    for sc in scenes:
        for uid, m in sc['moves'].items():
            if m is None:
                state.pop(uid, None); continue
            if isinstance(m[0], str):          # new unit: full spec
                state[uid] = list(m); emitted.discard(uid)
                if uid not in order: order.append(uid)
                continue
            st = state[uid]
            st[3], st[4] = m[0], m[1]
            if len(m) > 2 and m[2] is not None: st[5] = m[2]
            if len(m) > 3 and m[3] is not None: st[6] = m[3]
            if len(m) > 4 and m[4] is not None: st[2] = m[4]
        if sc['cities'] is not None:
            cities = [dict(name=c[0], lat=c[1], lon=c[2]) for c in sc['cities']]
        lat, lon, span = sc['view']
        out.append(dict(
            clock=sc['clock'], place=sc['place'], caption=sc['caption'], facts=sc['facts'],
            view=dict(lat=lat, lon=lon, span_km=span),
            units=[_u(u, state[u], emitted) for u in order if u in state],
            arrows=[{"side": a[0], "from": list(a[1]), "to": list(a[2]), "label": a[3]} for a in sc['arrows']],
            territory=[dict(side=t[0], countries=t[1], partial=t[2] if len(t) > 2 else []) for t in (sc['terr'] or [])],
            cities=cities))
    v0 = scenes[0]['view']
    d = dict(found=True, kind=kind, name=name, aliases=aliases, subtitle=subtitle, date=date, context=context,
             terrain=terrain, weather=weather, sides=sides,
             view=dict(lat=v0[0], lon=v0[1], span_km=v0[2] * (1.8 if kind == 'battle' else 1.4)),
             scenes=out, key_facts=key_facts, outcome=outcome, legacy=legacy, sources=sources)
    return d

def battle(**k): return _build('battle', **k)
def empire(**k): return _build('empire', **k)

ENTRIES = []
def add(d): ENTRIES.append(d); return d
