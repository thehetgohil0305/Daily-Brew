import json
from pathlib import Path
from evaluate import summary
for name in ['baseline','optimized']:
    p=Path(f'results_{name}.json'); rows=json.loads(p.read_text(encoding='utf-8'))
    expected=Path('eval/expected.md').read_text(encoding='utf-8').splitlines()
    for i,r in enumerate(rows):
        print(expected[i], '\nAnswer:',r['answer']); v=''
        while v not in ('y','n'):v=input('Good answer? y/n: ').strip().lower()
        r['good']=v=='y';p.write_text(json.dumps(rows,ensure_ascii=False,indent=2),encoding='utf-8')
    print(name,summary(rows))
