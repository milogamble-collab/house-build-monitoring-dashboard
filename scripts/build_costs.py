import json
import os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S=os.path.join(ROOT,'private','research','')
d=json.load(open(S+'costs.json'))
rows=[]
src=d['rows']+d['burford_road_labour_not_counted']
extra=os.path.join(S,'extra_costs.json')
if os.path.exists(extra):
    src+=json.load(open(extra))['rows']  # costs evidenced by email receipts, not Dext
src.sort(key=lambda r:(r['invoice_date'] or '9999', r['supplier']))
for i,r in enumerate(src,1):
    note=''
    if r['category']=='Labour':
        note=' (day rates before 20% CIS deduction)'
    rows.append({
      'id':'c%03d'%i,
      'date':r['invoice_date'] or '',
      'supplier':r['supplier'],
      'category':r['category'],
      'description':(r['description'] or '')+('' if r['invoice_date'] else ' (undated on the document)'),
      'invoice_no':str(r.get('invoice_no') or ''),
      'net':round(r.get('amount_site_net') or 0,2),
      'gross':round(r.get('amount_site_gross') or 0,2),
      'ambiguous_net':round(r.get('amount_ambiguous_net') or 0,2),
      'road_net':round(r.get('amount_burford_road_net_excluded') or 0,2),
      'invoice_net':r.get('net'),
      'paid':r.get('paid_status') or 'unknown',
      'evidence':r.get('site_evidence') or '',
      'link':r.get('web_url') or '',
    })
meta=[{'label':'Read from','value':'Dext Prepare invoice backups in OneDrive (83 documents matching Burford or the postcode, read in full), plus planning and council fee receipts from email'},
      {'label':'Read on','value':'30 December 2026'},
      {'label':'Counting rule','value':'net = part of the invoice the document itself ties to Burford Close. ambiguous_net = lines marked only "Burford", split days, or invoices showing only the company address. road_net = labour days written as "Burford Road".'}]
json.dump({'rows':rows,'meta':meta},open(os.path.join(ROOT,'private','data','costs.json'),'w'),indent=1)
print(len(rows), sum(r['net'] for r in rows), sum(r['gross'] for r in rows), sum(r['ambiguous_net'] for r in rows), sum(r['road_net'] for r in rows))
