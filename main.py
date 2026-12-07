#!/usr/bin/env python3
"""Calculate volunteer service hours with break deductions and per-person totals."""
import argparse,csv,json,sys
from pathlib import Path
REQUIRED=["volunteer","date","start","end","break_min"]
def run(rows):
    from datetime import datetime
        totals={}
        for r in rows:
            a=datetime.fromisoformat(r['date']+'T'+r['start']); b=datetime.fromisoformat(r['date']+'T'+r['end']); br=int(r['break_min']); mins=(b-a).total_seconds()/60-br
            if mins<0: raise ValueError('end must follow start and break cannot exceed shift')
            totals[r['volunteer']]=totals.get(r['volunteer'],0)+mins/60
        return {'hours':{k:round(v,2) for k,v in sorted(totals.items())},'total_hours':round(sum(totals.values()),2)}
def main():
 p=argparse.ArgumentParser(description="Calculate volunteer service hours with break deductions and per-person totals."); p.add_argument("input",type=Path); p.add_argument("--output",type=Path); a=p.parse_args()
 try:
  with a.input.open(newline="",encoding="utf-8-sig") as f:
   reader=csv.DictReader(f); missing=set(REQUIRED)-set(reader.fieldnames or [])
   if missing: raise ValueError("missing columns: "+", ".join(sorted(missing)))
   result=run(list(reader))
  data=json.dumps(result,indent=2,ensure_ascii=False)
  if a.output: a.output.write_text(data+"\n",encoding="utf-8")
  else: print(data)
 except (OSError,ValueError,KeyError,TypeError) as e: print("error: "+str(e),file=sys.stderr); return 2
 return 0
if __name__=="__main__": raise SystemExit(main())
