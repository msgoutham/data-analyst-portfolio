DATA_FILE='orders.csv'
TABLE='orders'
FIELDS=['order_id', 'order_date', 'region', 'category', 'quantity', 'unit_price_cents', 'unit_cost_cents', 'discount_pct', 'returned']
TYPES=['INTEGER', 'TEXT', 'TEXT', 'TEXT', 'INTEGER', 'INTEGER', 'INTEGER', 'INTEGER', 'INTEGER']

"""Run the included SQL against the bundled CSV using Python's SQLite library."""
from pathlib import Path
import csv, sqlite3
ROOT = Path(__file__).resolve().parent
def connect():
    db = sqlite3.connect(':memory:')
    db.row_factory = sqlite3.Row
    with (ROOT/'data'/DATA_FILE).open(newline='') as f:
        reader = csv.DictReader(f)
        fields = reader.fieldnames
        if fields != FIELDS:
            raise ValueError('Unexpected CSV schema')
        db.execute('CREATE TABLE '+TABLE+' ('+', '.join(f'"{n}" {t}' for n,t in zip(FIELDS,TYPES))+')')
        db.executemany('INSERT INTO '+TABLE+' VALUES ('+','.join('?' for _ in FIELDS)+')',
                       ([row[n] for n in FIELDS] for row in reader))
    return db
def run():
    dest=ROOT/'results'; dest.mkdir(exist_ok=True)
    with connect() as db:
        for path in sorted((ROOT/'queries').glob('*.sql')):
            cursor=db.execute(path.read_text())
            rows=cursor.fetchall()
            with (dest/(path.stem+'.csv')).open('w',newline='') as f:
                writer=csv.writer(f)
                writer.writerow([c[0] for c in cursor.description]); writer.writerows(rows)
            print(f'{path.name}: {len(rows)} rows')
if __name__ == '__main__':
    run()
