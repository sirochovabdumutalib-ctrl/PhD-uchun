"""Ilovalarni matnda birinchi tilga olinish tartibida qayta raqamlash (bir martalik).
Barcha «N-ilova» havolalari (oraliq «N–M-ilova», «N va M-ilova» ham) text/*.md va rasm skriptlarida yangilanadi,
6_ilovalar.md dagi bo'limlar yangi tartibda joylashtiriladi."""
import re, os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ORDER = [*range(1, 21), 56, *range(21, 39), 75, *range(39, 53), 55, *range(57, 75), 53, 54]
MAP = {old: new for new, old in enumerate(ORDER, 1)}
pat = re.compile(r'(\d+)((?:\s*(?:–|va|,)\s*\d+)*)(-ilova)')
def fix(s):
    def rep(m):
        head = str(MAP[int(m.group(1))])
        tail = re.sub(r'\d+', lambda k: str(MAP[int(k.group(0))]), m.group(2))
        return head + tail + m.group(3)
    return pat.sub(rep, s)
files = [f'text/{f}' for f in sorted(os.listdir('text')) if f.endswith('.md') and f[0].isdigit()]
files += ['scripts/34_map5_collector_age_repair.py', 'scripts/36_map7_repair_cost.py', 'scripts/38_map8_priority.py', 'scripts/43_fig310_mineralization.py', 'scripts/51_stat_audit.py']
for f in files:
    s = open(f, encoding='utf-8').read(); t = fix(s)
    if t != s: open(f, 'w', encoding='utf-8').write(t); print('yangilandi', f)
p = 'text/6_ilovalar.md'; s = open(p, encoding='utf-8').read()
parts = re.split(r'(?=^## \d+-ilova\n)', s, flags=re.M)
head, secs = parts[0], parts[1:]
secs.sort(key=lambda x: int(re.match(r'## (\d+)-ilova', x).group(1)))
secs = [x if x.endswith('\n\n') else x.rstrip('\n') + '\n\n' for x in secs]
open(p, 'w', encoding='utf-8').write(head + ''.join(secs).rstrip('\n') + '\n')
print('bo\'limlar:', len(secs))
