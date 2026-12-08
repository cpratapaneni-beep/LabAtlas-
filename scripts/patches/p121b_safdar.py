"""Correct Nabile Safdar's record against his Rollins faculty page (sph.emory.edu/profile/faculty/nabile-safdar):
Professor, Health Policy and Management (Rollins), and Vice Chair of Imaging Informatics in Radiology (SOM);
MD, MPH. The record said PhD; MPH and also listed Environmental Health and Global Health, which his page does not.
Usage: p121b_safdar.py <atlas.html>"""
import json, re, sys
path = sys.argv[1]
t = open(path, encoding='utf-8').read()
m = re.search(r'(<script id="atlasdata" type="application/json">)(.*?)(</script>)', t, re.S)
d = json.loads(m.group(2))
P, DE = d['pis'], d['depts']
i = next(k for k, p in enumerate(P) if p['n'] == 'Nabile Safdar')
name = lambda j: DE[j]['n']
assert [name(j) for j in P[i]['d']] == ['Radiology & Imaging', 'Health Policy & Management', 'Environmental Health', 'Global Health'], P[i]['d']
before = {j: sum(j in (p.get('d') or []) for p in P) for j in P[i]['d']}
assert all(DE[j]['c'] == before[j] for j in before), (before, [DE[j]['c'] for j in before])   # c is a headcount
for j in P[i]['d'][2:]:
    DE[j]['c'] -= 1
P[i]['d'] = P[i]['d'][:2]
P[i]['g'] = 'MD, MPH'
out = json.dumps(d, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
t = t[:m.start(2)] + out + t[m.end(2):]
open(path, 'w', encoding='utf-8').write(t)
print('fixed', i, P[i]['g'], [name(j) for j in P[i]['d']])
