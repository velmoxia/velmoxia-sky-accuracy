const A=require('astronomy-engine');const o=[];let mq=A.SearchMoonQuarter(new Date(Date.UTC(1950,0,1)));
while(mq.time.date<new Date(Date.UTC(2049,11,1))){o.push([mq.quarter,mq.time.date.toISOString()]);mq=A.NextMoonQuarter(mq);}
const s=[];for(let y=1950;y<2050;y++)for(let k=0;k<12;k++){const t=A.SearchSunLongitude(k*30,A.MakeTime(new Date(Date.UTC(y,2,20))).AddDays(k*30.44-15),40);if(t)s.push([k*30,t.date.toISOString()]);}
require('fs').writeFileSync('events.json',JSON.stringify({o,s}));console.log(o.length,s.length);
