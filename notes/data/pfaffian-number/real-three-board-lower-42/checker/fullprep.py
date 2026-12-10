import json
from pathlib import Path
rows=[tuple(map(int,l.split()))for l in Path('signedtuples.in').read_text().splitlines()]
needed={(q,a,x)for q,*ids in rows for a,x in enumerate(ids)}
refs=[r for r in json.loads(Path('live.json').read_text())if tuple(r[:3])in needed]
sel={i for q,a,x,J in refs for i in J}
Path('fullselect.in').write_text('\n'.join(map(str,sorted(sel))))
Path('fullrefs.json').write_text(json.dumps(refs,separators=(',',':')))
print('selected local queries',len(sel),'local records',len(needed))
