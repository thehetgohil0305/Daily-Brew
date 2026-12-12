import json,os,time
from pathlib import Path
from dotenv import load_dotenv
ROOT=Path(__file__).resolve().parent
load_dotenv()
def run(name,answer):
    path=ROOT/f'results_{name}.json'; rows=json.loads(path.read_text()) if path.exists() else []
    questions=(ROOT/'eval/questions.txt').read_text(encoding='utf-8').splitlines()
    if [r['question'] for r in rows]!=questions[:len(rows)]: raise ValueError('Delete stale results before rerunning')
    for q in questions[len(rows):]:
        row=answer(q); rows.append(row); path.write_text(json.dumps(rows,indent=2,ensure_ascii=False),encoding='utf-8'); print(name,len(rows),q,flush=True)
        time.sleep(float(os.getenv('EVAL_DELAY','2')))
    return rows
def summary(rows):
    if not rows:return None
    n=len(rows); a=sum(r['input_tokens'] for r in rows)/n;b=sum(r['output_tokens'] for r in rows)/n
    try: cost=(a*float(os.environ['INPUT_PRICE_USD'])+b*float(os.environ['OUTPUT_PRICE_USD']))/1000*float(os.environ['USD_INR'])
    except (KeyError,ValueError):cost=None
    return dict(count=n,input_tokens=round(a,2),output_tokens=round(b,2),latency_s=round(sum(r['latency_s'] for r in rows)/n,3),cost_inr=cost,good_answers=sum(r.get('good') is True for r in rows) if all('good' in r for r in rows) else None)
if __name__=='__main__':
    import baseline,optimized
    for name,fn in [('baseline',baseline.answer),('optimized',optimized.answer)]: print(name,summary(run(name,fn)))
