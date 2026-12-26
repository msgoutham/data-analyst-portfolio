"""Render a simple SVG chart from the analysis results."""
from pathlib import Path
import csv
from html import escape
ROOT=Path(__file__).resolve().parent
SOURCE='01_monthly.csv'
LABEL='month'
VALUE='net_revenue'
TITLE='Monthly net revenue (USD)'
MAXVAL=25000
with (ROOT/'results'/SOURCE).open(newline='') as f:
    rows=list(csv.DictReader(f))
width=800
height=110+len(rows)*34
parts=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" role="img" aria-label="{escape(TITLE)}">',
       f'<rect width="{width}" height="{height}" rx="14" fill="#101f35"/>',
       f'<text x="28" y="42" fill="#f2f7fb" font-family="Arial,sans-serif" font-size="24" font-weight="bold">{escape(TITLE)}</text>']
for i,row in enumerate(rows):
    y=68+i*34
    value=float(row[VALUE])
    bar=min(490,max(0,value/MAXVAL*490))
    parts.extend([f'<text x="28" y="{y+17}" fill="#d5e5ee" font-family="Arial,sans-serif" font-size="15">{escape(row[LABEL])}</text>',
                  f'<rect x="155" y="{y}" width="{bar:.1f}" height="23" rx="4" fill="#37c7b5"/>',
                  f'<text x="{165+bar:.1f}" y="{y+17}" fill="#d5e5ee" font-family="Arial,sans-serif" font-size="14">{value:,.2f}</text>'])
parts.append('</svg>')
(ROOT/'results/chart.svg').write_text('\n'.join(parts))
