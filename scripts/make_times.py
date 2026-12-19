import random,json
random.seed(7)
from skyfield.api import load
ts=load.timescale()
T=[]
for i in range(3000):
    y=random.uniform(1900.2,2049.8); T.append(y)
# convert to UTC datetime
import datetime as dt
out=[]
for y in T:
    yr=int(y); d0=dt.datetime(yr,1,1,tzinfo=dt.timezone.utc); d1=dt.datetime(yr+1,1,1,tzinfo=dt.timezone.utc)
    t=d0+(d1-d0)*(y-yr); out.append(t.isoformat().replace('+00:00','Z'))
json.dump(out,open('times.json','w'))
