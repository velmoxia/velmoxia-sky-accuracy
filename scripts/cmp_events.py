"""Compare lunar phases (1950-2049) and Sun ingresses into tropical signs from astronomy-engine
(events.json, from ae_events.js) with NASA JPL DE421 via Skyfield."""
import json,csv,numpy as np,os,skyfield_data
from skyfield.api import load,load_file
from skyfield import almanac
from skyfield.framelib import ecliptic_frame
from datetime import datetime
ts=load.timescale();eph=load_file(os.path.join(os.path.dirname(skyfield_data.__file__),'data','de421.bsp'))
d=json.load(open('events.json'))
t,y=almanac.find_discrete(ts.utc(1949,12,1),ts.utc(2050,1,1),almanac.moon_phases(eph))
sk={}
for ti,yi in zip(t,y): sk.setdefault(int(yi),[]).append(ti.tt)
rows=[]
for q,s in d['o']:
    tt=ts.from_datetime(datetime.fromisoformat(s.replace('Z','+00:00'))).tt
    a=np.array(sk[q]);rows.append(['moon_phase',q,s,round(float(abs(a-tt).min()*86400),1)])
e=eph['earth'];sun=eph['sun']
for L,s in d['s']:
    t0=ts.from_datetime(datetime.fromisoformat(s.replace('Z','+00:00')))
    lat,lon,_=e.at(t0).observe(sun).apparent().frame_latlon(ecliptic_frame)
    dl=((lon.degrees-L+180)%360-180)*3600; rows.append(['sun_ingress',L,s,round(float(abs(dl)/(3600*0.9856)*86400),1)])
with open('events_diff_seconds.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['event','value','utc_astronomy_engine','abs_diff_seconds']); w.writerows(rows)
for k in ['moon_phase','sun_ingress']:
    v=np.array([r[3] for r in rows if r[0]==k]); print(k,len(v),'median',np.median(v),'max',v.max())
