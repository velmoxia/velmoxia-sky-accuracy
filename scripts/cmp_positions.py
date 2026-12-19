"""Compare astronomy-engine apparent geocentric ecliptic longitudes (true ecliptic of date)
with NASA JPL DE421 via Skyfield. Input: times.json (UTC ISO), ae.json (from ae_positions.js)."""
import json,csv,numpy as np
from skyfield.api import load,load_file
from skyfield.framelib import ecliptic_frame
import skyfield_data,os
BSP=os.path.join(os.path.dirname(skyfield_data.__file__),'data','de421.bsp')
ts=load.timescale(); eph=load_file(BSP)
T=json.load(open('times.json')); AE=json.load(open('ae.json'))
names={'Sun':'sun','Moon':'moon','Mercury':'mercury','Venus':'venus','Mars':'mars','Jupiter':'jupiter barycenter','Saturn':'saturn barycenter','Uranus':'uranus barycenter','Neptune':'neptune barycenter','Pluto':'pluto barycenter'}
from datetime import datetime
t=ts.from_datetimes([datetime.fromisoformat(s.replace('Z','+00:00')) for s in T]); e=eph['earth']
rows=[[s] for s in T]; summ=[]
for b,k in names.items():
    lat,lon,_=e.at(t).observe(eph[k]).apparent().frame_latlon(ecliptic_frame)
    a=np.array([x[b][0] for x in AE]); d=((a-lon.degrees+180)%360-180)*3600
    for i,v in enumerate(d): rows[i].append(round(float(v),3))
    summ.append([b,len(d),round(float(np.median(abs(d))),2),round(float(np.percentile(abs(d),99)),2),round(float(abs(d).max()),2)])
with open('positions_diff_arcsec.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['utc']+list(names)); w.writerows(rows)
with open('positions_summary.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['body','n','median_abs_arcsec','p99_abs_arcsec','max_abs_arcsec']); w.writerows(summ)
for r in summ: print(r)
