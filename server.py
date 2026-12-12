import sqlite3,json
from pathlib import Path
from datetime import datetime,timedelta
from fastapi import FastAPI,HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from seed import seed
ROOT=Path(__file__).resolve().parent
if not (ROOT/'dailybrew.db').exists():seed()
app=FastAPI();app.add_middleware(CORSMiddleware,allow_origins=['http://localhost:5173','http://127.0.0.1:5173'],allow_methods=['GET','POST'],allow_headers=['*'])
def query(sql,args=()):
 with sqlite3.connect(ROOT/'dailybrew.db') as db:
  db.row_factory=sqlite3.Row;return [dict(r) for r in db.execute(sql,args)]
def flag(o):
 o['delayed']=bool(o['status']=='shipped' and o['shipped_at'] and datetime.fromisoformat(o['shipped_at'])<datetime.now()-timedelta(days=7));return o
@app.get('/api/orders')
def orders(q:str=''):
 q=q.strip();
 if not q:return []
 return [flag(o) for o in query('SELECT * FROM orders WHERE customer_phone IN (SELECT customer_phone FROM orders WHERE customer_phone=? UNION SELECT customer_phone FROM orders WHERE order_id=? UNION SELECT customer_phone FROM orders WHERE awb=?) ORDER BY created_at DESC',(q,q.upper(),q.upper()))]
@app.get('/api/overview')
def overview():
 rows=[flag(o) for o in query('SELECT * FROM orders')];return dict(total=len(rows),delayed=sum(o['delayed'] for o in rows),delivered=sum(o['status']=='delivered' for o in rows),tickets=query("SELECT count(*) n FROM tickets WHERE status='open'")[0]['n'])
@app.get('/api/tickets')
def tickets():
 out=[]
 for t in query("SELECT * FROM tickets WHERE status='open' ORDER BY created_at DESC"):
  rows=query('SELECT * FROM orders WHERE customer_phone=? ORDER BY created_at DESC LIMIT 1',(t['customer_phone'],));o=flag(rows[0]) if rows else None
  replies={'packed':'has been packed and is awaiting dispatch.','shipped':'has shipped. Tracking number: '+(o['awb'] if o else '')+'.','delivered':'is marked delivered. Please tell us if you did not receive it.','returned':'is marked returned. We can review the next steps with you.'}
  t.update(order=o,multiple=query("SELECT count(*) n FROM tickets WHERE customer_phone=? AND status='open'",(t['customer_phone'],))[0]['n']>1,reply=(f"Hi {o['customer_name']}, sorry for the inconvenience. Your latest order {o['order_id']} {replies[o['status']]}" if o else 'Please share your order number so we can help.'));out.append(t)
 return out
class Question(BaseModel):question:str
@app.post('/api/chat')
def chat(body:Question):
 from optimized import answer
 try:return answer(body.question)
 except Exception:raise HTTPException(503,'AI unavailable. Check local API configuration and rate limits.')
@app.get('/api/results')
def results():
 from evaluate import summary
 return {n:summary(json.loads((ROOT/f'results_{n}.json').read_text(encoding='utf-8'))) if (ROOT/f'results_{n}.json').exists() else None for n in ['baseline','optimized']}
