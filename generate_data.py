"""Regenerate both synthetic datasets deterministically."""
from pathlib import Path
import random, csv, sqlite3, datetime, json
root=Path(__file__).resolve().parent
sales=root/'retail-sales-analysis'
sla=root/'warehouse-sla-analysis'
def writecsv(path,fields,rows):
 with path.open('w',newline='') as f:
  w=csv.writer(f); w.writerow(fields); w.writerows(rows)
r=random.Random(42)
rows=[]
for i in range(1,1201):
 day=datetime.date(2025,1,1)+datetime.timedelta(days=r.randrange(365))
 region=r.choice(['North','South','East','West'])
 category=r.choice(['Accessories','Electronics','Home'])
 price={'Accessories':1800,'Electronics':12500,'Home':4200}[category]+r.randrange(-250,251)
 cost=round(price*r.uniform(.48,.77))
 qty=r.randint(1,5); discount=r.choice([0,0,5,10,15]); returned=r.random()<.055
 rows.append((i,day.isoformat(),region,category,qty,price,cost,discount,int(returned)))
writecsv(sales/'data/orders.csv',['order_id','order_date','region','category','quantity','unit_price_cents','unit_cost_cents','discount_pct','returned'],rows)
r=random.Random(91); rows=[]
for i in range(1,1501):
 day=datetime.date(2025,1,1)+datetime.timedelta(days=r.randrange(365))
 wh=r.choice(['Central','East','South'])
 priority=r.choice(['Standard','Standard','Express'])
 target=8 if priority=='Express' else 24
 hours=round(max(.5,r.gauss(target*.76+(3 if wh=='East' else 0),target*.30)),2)
 rows.append((i,day.isoformat(),wh,priority,target,hours))
writecsv(sla/'data/shipments.csv',['shipment_id','order_date','warehouse','priority','sla_hours','dispatch_hours'],rows)
