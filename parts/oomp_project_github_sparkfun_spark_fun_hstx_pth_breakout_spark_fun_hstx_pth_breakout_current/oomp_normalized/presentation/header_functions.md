# SparkFun HSTX PTH Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J2 · I²C access

Connect a controller to the clock and data pair · Exposes /3.3V, /CK+/HSTX2, /CK-/HSTX3, /D0+/HSTX6, /D0-/HSTX7, /D1+/HSTX4, /D1-/HSTX5 and more · connects to J1 Conn_01x22_FPC_0.5mm_RA

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | /3.3V | J1.1 (Pin_1) |
| 11 | /CK+/HSTX2 | J1.14 (Pin_14) |
| 12 | /CK-/HSTX3 | J1.15 (Pin_15) |
| 15 | /D0+/HSTX6 | J1.20 (Pin_20) |
| 16 | /D0-/HSTX7 | J1.21 (Pin_21) |
| 13 | /D1+/HSTX4 | J1.17 (Pin_17) |
| 14 | /D1-/HSTX5 | J1.18 (Pin_18) |
| 9 | /D2+/HSTX0 | J1.11 (Pin_11) |
| 10 | /D2-/HSTX1 | J1.12 (Pin_12) |
| 7 | /D3+/NC | J1.8 (Pin_8) |
| 8 | /D3-/NC | J1.9 (Pin_9) |
| 5 | /IO0/IO28 | J1.6 (Pin_6) |
| 4 | /IO1/IO29 | J1.5 (Pin_5) |
| 3 | /SCL | J1.3 (Pin_3) |
| 2 | /SDA | J1.2 (Pin_2) |
| 17 | GND | J1.10 (Pin_10), J1.13 (Pin_13), J1.16 (Pin_16), J1.19 (Pin_19), J1.22 (Pin_22), J1.4 (Pin_4), J1.7 (Pin_7) |
| 6 | GND | J1.10 (Pin_10), J1.13 (Pin_13), J1.16 (Pin_16), J1.19 (Pin_19), J1.22 (Pin_22), J1.4 (Pin_4), J1.7 (Pin_7) |
