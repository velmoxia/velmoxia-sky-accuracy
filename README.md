# Velmoxia Sky Accuracy

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25421044.svg)](https://doi.org/10.5281/zenodo.25421044)

**How accurate is the sky we show? We checked against NASA.**

Velmoxia publishes the daily sky (Sun, Moon, planets, signs, real constellations, ascendant) on
[velmoxia.com/signos](https://velmoxia.com/signos/) and in tools that anyone can paste into their own website.
All of it is computed in the reader's browser with the open-source library
[astronomy-engine](https://github.com/cosinekitty/astronomy) 2.1.19 (Don Cross, MIT licence).

This repository is the public test of that accuracy against the NASA JPL DE421 ephemeris,
read through [Skyfield](https://rhodesmill.org/skyfield/). Anyone can run it again.

## Results

Apparent geocentric ecliptic longitude (true ecliptic and equinox of date), 3000 random instants, 1900 to 2049.
Absolute difference in arcseconds:

| Body | Median | 99th percentile | Maximum |
|---|---:|---:|---:|
| Sun | 0.6″ | 2.5″ | 3.2″ |
| Moon | 5.3″ | 22.1″ | 26.5″ |
| Mercury | 1.7″ | 7.3″ | 11.3″ |
| Venus | 1.2″ | 10.7″ | 19.7″ |
| Mars | 0.9″ | 7.6″ | 12.8″ |
| Jupiter | 2.4″ | 7.9″ | 10.1″ |
| Saturn | 2.6″ | 10.8″ | 12.8″ |
| Uranus | 3.2″ | 10.8″ | 12.0″ |
| Neptune | 10.2″ | 17.7″ | 18.5″ |
| Pluto | 1.6″ | 4.5″ | 4.9″ |

Events:

| Event | Count | Median | Maximum |
|---|---:|---:|---:|
| Lunar phases (new, first quarter, full, last quarter), 1950 to 2049 | 4943 | 39 s | 62 s |
| Sun entering each tropical sign (0°, 30°, ... 330°), 1950 to 2049 | 1200 | 10 s | 59 s |

In plain words: every time we publish (a sign change, a full moon) is right to the minute.
One arcsecond is the width of a 1-euro coin seen from 4.8 km. The largest difference, 26.5″ for the Moon,
is less than 1/70 of the Moon's own width in the sky.

## Three kinds of data

Every number on our pages carries a label:

- **measured**: it is in the sky and any telescope can confirm it (positions, phases, retrograde motion, eclipses, IAU constellation).
- **calculated**: exact geometry from time and place (ascendant, angles between planets, sunrise).
- **convention**: a rule chosen by people (twelve 30° signs, houses, aspect orbs). We compute these exactly; we do not validate them.

This test covers the measured data. Constellations use the official IAU boundaries (Delporte, 1930).

## Run it yourself

```
pip install skyfield skyfield-data numpy
npm install astronomy-engine@2.1.19
cd scripts
python3 make_times.py          # 3000 random UTC instants (seed 7) -> times.json
node ae_positions.js           # astronomy-engine positions -> ae.json
python3 cmp_positions.py       # compare with JPL DE421 -> CSV files
node ae_events.js              # phases and Sun ingresses -> events.json
python3 cmp_events.py          # compare with JPL DE421 -> CSV file
```

`skyfield-data` ships the DE421 file, so no download from NASA is needed.

## Files

- `scripts/`: the five scripts above.
- `results/times.json`: the 3000 instants.
- `results/positions_diff_arcsec.csv`: signed difference (astronomy-engine minus JPL) for every instant and body.
- `results/positions_summary.csv`: the table above.
- `results/events_diff_seconds.csv`: every phase and ingress with its time difference.

## Notes and limits

- DE421 covers 1900 to 2050, so the test stays inside that range.
- Outer planets and Pluto use the planetary-system barycentre in DE421; the offset from the planet centre is far below 1″.
- For Sun ingresses, the longitude difference at the computed instant is converted to time with the Sun's mean speed (0.9856° per day).
- Both sides use their own Delta T model; part of the lunar difference comes from that.

## Licence and citation

Data and text: CC BY 4.0. Scripts: MIT. Please cite:

> Ramos Coelho, B. (2026). *Velmoxia Sky Accuracy: astronomy-engine vs NASA JPL DE421, 1900-2049* (v1.0) [Data set]. Zenodo. https://doi.org/10.5281/zenodo.25421044

DOI for all versions: [10.5281/zenodo.25421043](https://doi.org/10.5281/zenodo.25421043).

Author: Bernardo Ramos Coelho, Velmoxia, 2026.

---

**Resumo em português.** Comparámos os cálculos do céu da Velmoxia com as efemérides da NASA JPL (DE421).
Em 3000 datas de 1900 a 2049, a maior diferença é de 26,5″ (Lua). Em 4943 fases da Lua e 1200 entradas do Sol nos signos,
a diferença máxima é de 1 minuto. Qualquer pessoa pode repetir o teste com os scripts deste repositório.
