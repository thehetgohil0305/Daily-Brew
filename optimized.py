import json,re,time
from rank_bm25 import BM25Okapi
from baseline import ROOT,SYSTEM_PROMPT,call_llm
entries=json.loads((ROOT/'kb/knowledge.json').read_text(encoding='utf-8'))
def tokens(s): return re.findall(r'\w+',s.lower())
index=BM25Okapi([tokens(e['topic']+' '+e['text']) for e in entries])
def retrieve(q):
    q=q.lower()
    if 'kitne din' in q: q+=' storage opened days refrigerated'
    if 'kaise' in q: q+=' prepare mix teaspoon'
    scores=index.get_scores(tokens(q))
    return [entries[i] for i in sorted(range(len(entries)),key=lambda i:scores[i],reverse=True)[:3] if scores[i]>0]
def answer(question):
    start=time.perf_counter(); selected=retrieve(question)
    text,a,b=call_llm(SYSTEM_PROMPT.format(kb=json.dumps(selected,ensure_ascii=False)),question)
    return dict(question=question,answer=text,input_tokens=a,output_tokens=b,latency_s=round(time.perf_counter()-start,3),retrieved=[e['id'] for e in selected])
if __name__=='__main__':
    from evaluate import run
    run('optimized',answer)
