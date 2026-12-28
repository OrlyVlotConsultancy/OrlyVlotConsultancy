"""Vergelijk de geplande en heropende mediagroepen in twee lokale CSV-bestanden."""
import csv
import sys
import re
from urllib.parse import urlsplit, parse_qsl
from collections import defaultdict

def read(path, live):
    result = {}
    fields = ['publiek','variant','plaatsing','bestand','meeturl'] + (['advertentie_id'] if live else [])
    with open(path,encoding='utf-8-sig',newline='') as f:
        rows=csv.DictReader(f,delimiter=';')
        if not rows.fieldnames or not set(fields).issubset(rows.fieldnames):
            raise ValueError('Kolommen nodig in '+path+' '+', '.join(fields))
        for i,row in enumerate(rows,2):
            if None in row or not all((row.get(k) or '').strip() for k in fields):
                raise ValueError(f'Onvolledige regel {i} in {path}')
            key=tuple(row[k].strip() for k in fields[:3])
            if key in result: raise ValueError('Dubbele regel voor '+' / '.join(key))
            result[key]={k:row[k].strip() for k in fields}
    return result

def check(plan, actual):
    if not plan:raise ValueError('Leeg productieregister')
    issues=[]
    tracking=defaultdict(set)
    ids=defaultdict(set)
    rev=defaultdict(set)
    for k in sorted(set(plan)|set(actual)):
        name=' / '.join(k)
        if k not in actual:
            issues.append(name+' ontbreekt')
            continue
        if k not in plan:
            issues.append(name+' buiten planning')
            continue
        p,a=plan[k],actual[k]
        if a['bestand']!=p['bestand']:issues.append(name+' ander bestand')
        ids[k[:2]].add(a['advertentie_id'])
        rev[a['advertentie_id']].add(k[:2])
        def canonical(raw):
            u=urlsplit(raw)
            return (u.scheme,u.netloc.lower(),u.path,sorted(parse_qsl(u.query,keep_blank_values=True)),u.fragment)
        url=canonical(a['meeturl'])
        if url!=canonical(p['meeturl']):issues.append(name+' afwijkende bestemming of parameters')
        if url[0]!='https' or not url[1]:issues.append(name+' controleer HTTPS en bestemming')
        q=defaultdict(list)
        for field,v in url[3]:q[field.lower()].append(v.strip())
        for field in ('utm_source','utm_medium','utm_campaign','utm_content'):
            if len(q[field])!=1 or not q[field][0]:issues.append(name+' controleer '+field)
        if re.search(r'[{}]',a['meeturl']):issues.append(name+' dynamische waarden nog verifiëren')
        elif all(len(q[f])==1 and q[f][0] for f in ('utm_source','utm_medium','utm_campaign','utm_content')):
            tracking[tuple(q[f][0] for f in ('utm_source','utm_medium','utm_campaign','utm_content'))].add(k[:2])
    for key,vals in ids.items():
        if len(vals)>1:issues.append(' / '.join(key)+' meerdere advertentie-ID’s')
    for key,vals in rev.items():
        if len(vals)>1:issues.append(key+' gekoppeld aan meerdere varianten')
    for vals in tracking.values():
        if len(vals)>1:issues.append('Zelfde UTM-combinatie voor '+', '.join('/'.join(k) for k in sorted(vals)))
    return issues

if __name__=='__main__':
    try:
        if len(sys.argv)!=3:raise ValueError('Gebruik python controle.py plan.csv heropend.csv')
        p,a=read(sys.argv[1],False),read(sys.argv[2],True)
        issues=check(p,a)
        print(f'{len(p)} gepland, {len(a)} gelezen, {len(issues)} aandachtspunten')
        for s in issues:print(s)
        sys.exit(int(bool(issues)))
    except (ValueError,OSError,csv.Error) as e:
        sys.exit(str(e))
