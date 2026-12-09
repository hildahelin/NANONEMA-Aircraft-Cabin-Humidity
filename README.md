# NANONEMA – Smart Humidity System for Aircraft Cabins

*NANONEMA – Nanoteknoloji Tabanlı Akıllı Nem Yönetim Sistemi ile Uçaklarda Nem Arttırma*

High-school research project submitted to the **TÜBİTAK High School Research Project Competition** (main field: Technological Design).

## The problem

Cabin air on long flights is very dry, often below 30 % relative humidity, which causes dry skin, eye irritation and breathing problems for passengers and crew. Some aircraft (Airbus A350, Boeing 787) carry a humidification system, but it needs a lot of water: around 50–100 litres for a 10-hour flight. That water adds weight, and weight costs fuel and energy.

**Goal:** raise cabin humidity while using much less water than an active humidifier.

## Why the cabin is dry

Cabin air comes from the engines' bleed-air system. It is heated, passed through the Air Cycle Machine (ACM), cooled, filtered and mixed with outside air, and it loses moisture at every step. At cruise altitude the outside air is already very dry. I drew the bleed-air and air-conditioning schematics of the Boeing 737 for the report:

<p>
  <img src="images/bleed-air-schematic.jpg" width="48%" alt="Bleed air system schematic">
  <img src="images/air-conditioning-pack-schematic.jpg" width="48%" alt="Air conditioning pack schematic">
</p>

## The system

NANONEMA has three parts, controlled by a data-driven loop (collect data → analyse → decide → act):

<img src="images/data-driven-control-stages.jpg" width="60%" alt="Data-driven control stages">

### 1. Nanoparticle misting system
SiO₂ (hydrophilic, spreads evenly and lowers condensation risk) and TiO₂ (photocatalytic and antibacterial) nanoparticles, passed through HEPA filters, turn water into fine micro/nano droplets that stay in the air longer.

<p>
  <img src="images/misting-system-front.jpg" width="40%" alt="Misting system, front">
  <img src="images/misting-system-side.jpg" width="40%" alt="Misting system, side">
</p>

### 2. Humidity-blocking filter (SOLIDWORKS)
Graphene, carbon nanotubes and nanoparticle silicon selectively trap water molecules while letting oxygen and nitrogen through. The stored moisture is released again when the cabin air dries, so no water is wasted and condensation is limited. It can be fitted to the central air circulation, or near the cabin walls and ceiling.

<p>
  <img src="images/filter-back.jpg" width="32%" alt="Filter, back">
  <img src="images/filter-side.jpg" width="32%" alt="Filter, side">
  <img src="images/filter-front.jpg" width="32%" alt="Filter, front">
</p>

### 3. Smart sensor unit (SOLIDWORKS)
An SHT10 humidity sensor on a PCB measures cabin conditions continuously. Data is stored in PostgreSQL and analysed in Python; a supervised-learning model (scikit-learn linear regression) predicts humidity for control. A panel lets the cabin crew monitor and override the system.

<p>
  <img src="images/sensor-unit-side.jpg" width="40%" alt="Sensor unit, side">
  <img src="images/sensor-unit-front.jpg" width="40%" alt="Sensor unit, front">
</p>

## Why these materials

| Material | Used in | Why |
|---|---|---|
| SiO₂ (silicon dioxide) | Misting system | Hydrophilic, holds water well; spreads evenly, which lowers condensation risk |
| TiO₂ (titanium dioxide) | Misting system | Photocatalytic: under UV it splits water into smaller droplets; antibacterial, cleans the air |
| HEPA filters | Misting system | Keep the nanoparticles themselves out of the cabin air |
| Graphene | Humidity-blocking filter | Holds water very efficiently; pore structure traps H₂O but lets O₂ and N₂ through |
| Carbon nanotubes | Humidity-blocking filter | Part of the nanofilter structure with graphene |
| Nanoparticle silicon | Humidity-blocking filter | Flexible, durable layer so the filter lasts longer |
| SHT10 sensor + PCB | Sensor unit | Digital humidity sensor for continuous monitoring |

## How the control loop works

1. **Collect:** the SHT10 sensor reads cabin humidity continuously.
2. **Analyse:** readings are stored in PostgreSQL and processed in Python (NumPy, Pandas).
3. **Decide:** a linear-regression model (scikit-learn) predicts where humidity is going.
4. **Act:** if humidity is low, the mister switches on and the filter releases stored moisture; if it is high, the filter traps it, which also lowers the risk of condensation and corrosion.

## Test and results

The system was tested in a closed laboratory room. Relative humidity was measured with a hygrometer (0–100 % RH, ±2 %) every hour for 9 hours, in two rooms with the same starting humidity: one without the prototype and one with it.

| | Start | After 9 h | Change |
|---|---|---|---|
| Without prototype | 10.37 % | 11.72 % | +1.35 % |
| With prototype | 10.37 % | 34.50 % | **+24.13 %** |

<img src="images/humidity-results.jpg" width="70%" alt="Relative humidity over 9 hours">

The hourly data is in [`data/humidity_measurements.csv`](data/humidity_measurements.csv).

### Reading the graph

- Without the prototype, humidity rose by only about 0.15 % per hour.
- With the prototype, it rose by 4.6 % in the first hour, then the rate slowed step by step (1.5 % in the last hour).
- After 9 hours the room reached 34.5 %, above the 30 % level below which dry air starts to affect health.

## Code

[`code/humidity_analysis.py`](code/humidity_analysis.py) calculates the hourly and total change for both rooms and plots the graph above.

```bash
pip install -r requirements.txt
python code/humidity_analysis.py
```

## Limitations and next steps

- A single test run: more runs, a larger data set and different cabin temperatures are needed
- The hygrometer is accurate to only ±2 %; more precise sensors would improve control
- Water and energy savings were argued but not yet measured
- Real-time monitoring during flight would let the model adapt to changing conditions
- Lower-cost nanoparticle production with the sol-gel method (TEOS / TTIP precursors), placed where hot bleed air enters the aircraft:

<img src="images/sol-gel-integration.jpg" width="60%" alt="Sol-gel integration into the aircraft">

## Selected references

- O'Donnell, A. & Donnini, G. (1991). *Air quality, ventilation, temperature and humidity in aircraft.*
- Zhao, H. et al. (2009). Experimental study on the performance of an aircraft environmental control system. *Applied Thermal Engineering*, 29(16).
- Ku, C. A. & Chung, C. K. (2023). Advances in humidity nanosensors and their application. *Sensors*, 23(4).
- Michaelis, S. (2018). Aircraft clean air requirements using bleed air systems. *Engineering*, 10(4).
- Wolkoff, P. (2018). Indoor air humidity, air quality, and health – an overview. *Int. J. of Hygiene and Environmental Health*, 221(3).

The full list of 26 references is in the project report.

## Repository structure

```
README.md
requirements.txt
code/humidity_analysis.py
data/humidity_measurements.csv
images/            schematics, SOLIDWORKS models and result graph
```

---
**Helin Uluğtürken** · Mechanical Engineering, Politecnico di Torino · [LinkedIn](https://www.linkedin.com/in/helin-hilda-uluğtürken6344)
