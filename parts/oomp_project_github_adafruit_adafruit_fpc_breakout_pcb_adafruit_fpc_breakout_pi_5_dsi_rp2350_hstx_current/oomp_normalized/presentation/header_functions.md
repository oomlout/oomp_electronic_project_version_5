# Adafruit FPC Breakout Pi 5 DSI RP2350 HSTX · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes CAM_3V3, CAM_IO0, CAM_IO1, CAM_SCL, CAM_SDA, CK+, CK- and more · connects to CN1 22p BOTTOM 0.5mm FPC

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 17 | CAM_3V3 | CN1.22 |
| 13 | CAM_IO0 | CN1.17 |
| 14 | CAM_IO1 | CN1.18 |
| 15 | CAM_SCL | CN1.20 |
| 16 | CAM_SDA | CN1.21 |
| 7 | CK+ | CN1.9 |
| 6 | CK- | CN1.8 |
| 3 | D0+ | CN1.3 |
| 2 | D0- | CN1.2 |
| 5 | D1+ | CN1.6 |
| 4 | D1- | CN1.5 |
| 9 | D2+ | CN1.12 |
| 8 | D2- | CN1.11 |
| 11 | D3+ | CN1.15 |
| 10 | D3- | CN1.14 |
| 1 | GND | CN1.1, CN1.10, CN1.13, CN1.16, CN1.19, CN1.4, CN1.7 |
| 12 | GND | CN1.1, CN1.10, CN1.13, CN1.16, CN1.19, CN1.4, CN1.7 |
