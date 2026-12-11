# The Apple

[![KiBot](https://github.com/Mackenzie-Savoy/TheApple-DSPIC33EV-Motor-Controller/actions/workflows/kibot.yml/badge.svg)](https://github.com/Mackenzie-Savoy/TheApple-DSPIC33EV-Motor-Controller/actions/workflows/kibot.yml)

The Apple: a 3-phase BLDC motor controller using a dsPIC33EV.

| Top | Bottom |
|:---:|:---:|
| ![Top](docs/img/board-top.png) | ![Bottom](docs/img/board-bottom.png) |

## Features

- dsPIC33EV32GM103 MCU
- Six half-bridge FET pairs (MCAC50N10Y, 100 V) driven by UCC27212 gate drivers
- Inline phase current sensing on A and C with INA240
- Isolated CAN (ADuM1281 + MCP2551)
- Hall sensor and temperature inputs
- MAX17552 buck regulators running from about 48 V VBRIDGE
- 83.8 × 55.1 mm 4-layer board

## Block diagram

![Top-level schematic](docs/img/sch-top.svg)

## Schematic sheets

### Buck Regulators
![Buck Regulators](docs/img/sch-buck-regulators.svg)

### CAN TRx and Connector
![CAN TRx and Connector](docs/img/sch-can-trx-and-connector.svg)

### Inverter
![Inverter](docs/img/sch-inverter.svg)

### Microcontroller
![Microcontroller](docs/img/sch-microcontroller.svg)

### Mid Current Sens
![Mid Current Sens](docs/img/sch-mid-current-sens.svg)

### Mounting Holes and Terminals
![Mounting Holes and Terminals](docs/img/sch-mounting-holes-and-terminals.svg)
