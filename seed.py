import csv,random,sqlite3
from datetime import datetime,timedelta
from pathlib import Path
ROOT=Path(__file__).resolve().parent
FIELDS='order_id customer_phone customer_name created_at status courier awb pincode items total shipped_at'.split()
def seed():
 r=random.Random(42); now=datetime.now().replace(microsecond=0)
 rows=[['DB10231','9876500011','Asha R','2026-11-20T10:12:00','shipped','Delhivery','DL883201','560034','Cold Brew 6-pack x1',540,'2026-11-21T10:12:00'],['DB10232','9876500022','Rohit K','2026-11-21T14:40:00','delivered','BlueDart','BD772110','400050','Beans 250g x2',798,'2026-11-22T14:40:00'],['DB10233','9876500011','Asha R','2026-11-25T09:05:00','packed','','','560034','Instant Coffee x3',747,''],['DB10234','9876500033','Meera S','2026-11-18T18:22:00','returned','Delhivery','DL883355','110017','Cold Brew 6-pack x1',540,'2026-11-19T18:22:00']]
 for i in range(996):
  c=r.randrange(300); created=now-timedelta(days=r.randrange(3,60),hours=r.randrange(24)); status=r.choice(['packed','shipped','delivered','returned']); courier=r.choice(['Delhivery','BlueDart']) if status!='packed' else ''; item,price=r.choice([('Cold Brew 6-pack x1',540),('Beans 250g x2',798),('Instant Coffee x3',747)])
  rows.append([f'DB{11000+i}',f'90000{c:05}',f'Sample Customer {c+1}',created.isoformat(),status,courier,f'AWB{11000+i}' if courier else '',str(400000+c),item,price,(created+timedelta(days=1)).isoformat() if courier else ''])
 tickets=[['T501','9876500011','2026-11-26T11:00:00','whatsapp','where is my order??','open'],['T502','9876500033','2026-11-26T12:30:00','email','I never got my coffee, refund please','open'],['T503','9876500011','2026-11-27T11:00:00','email','Any update?','open']]
 tf='ticket_id customer_phone created_at channel message status'.split()
 for name,fields,data in [('orders',FIELDS,rows),('tickets',tf,tickets)]:
  with (ROOT/'data'/f'{name}.csv').open('w',newline='',encoding='utf-8') as f: wr=csv.writer(f);wr.writerow(fields);wr.writerows(data)
 with sqlite3.connect(ROOT/'dailybrew.db') as db:
  db.executescript('DROP TABLE IF EXISTS orders; DROP TABLE IF EXISTS tickets; CREATE TABLE orders(order_id TEXT PRIMARY KEY,customer_phone TEXT,customer_name TEXT,created_at TEXT,status TEXT,courier TEXT,awb TEXT,pincode TEXT,items TEXT,total INTEGER,shipped_at TEXT); CREATE TABLE tickets(ticket_id TEXT PRIMARY KEY,customer_phone TEXT,created_at TEXT,channel TEXT,message TEXT,status TEXT); CREATE INDEX idx_phone_date ON orders(customer_phone,created_at DESC); CREATE INDEX idx_awb ON orders(awb); CREATE INDEX idx_ticket_phone_status ON tickets(customer_phone,status);')
  db.executemany('INSERT INTO orders VALUES (?,?,?,?,?,?,?,?,?,?,?)',rows);db.executemany('INSERT INTO tickets VALUES (?,?,?,?,?,?)',tickets)
if __name__=='__main__':seed()
