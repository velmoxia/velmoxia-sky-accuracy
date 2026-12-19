const A=require('astronomy-engine');const T=require('./times.json');
const B=['Sun','Moon','Mercury','Venus','Mars','Jupiter','Saturn','Uranus','Neptune','Pluto'];
const out=T.map(s=>{const t=A.MakeTime(new Date(s));const r={};for(const b of B){const v=A.GeoVector(b,t,true);const e=A.Ecliptic(v);r[b]=[e.elon,e.elat];}return r;});
require('fs').writeFileSync('ae.json',JSON.stringify(out));
