# Adafruit Proto Under Plate Pi Cow Bell · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Digital I/O

Connect external digital inputs or outputs · Exposes GND, IO0, IO1, IO2, IO3, IO4, IO5 and more · connects to CB1 PICOWBELL_DUALSMTTHM / CONN1 STEMMA_I2C_QT

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 13 | GND | CB1.S15 (GND), CB1.S16 (GND), CB1.S25 (GND), CB1.S26 (GND), CB1.S35 (GND), CB1.S36 (GND), CB1.S45 (GND), CB1.S46 (GND), CB1.S5 (GND), CB1.S55 (GND), CB1.S56 (GND), CB1.S6 (GND) and 28 more in the pin evidence |
| 18 | GND | CB1.S15 (GND), CB1.S16 (GND), CB1.S25 (GND), CB1.S26 (GND), CB1.S35 (GND), CB1.S36 (GND), CB1.S45 (GND), CB1.S46 (GND), CB1.S5 (GND), CB1.S55 (GND), CB1.S56 (GND), CB1.S6 (GND) and 28 more in the pin evidence |
| 3 | GND | CB1.S15 (GND), CB1.S16 (GND), CB1.S25 (GND), CB1.S26 (GND), CB1.S35 (GND), CB1.S36 (GND), CB1.S45 (GND), CB1.S46 (GND), CB1.S5 (GND), CB1.S55 (GND), CB1.S56 (GND), CB1.S6 (GND) and 28 more in the pin evidence |
| 8 | GND | CB1.S15 (GND), CB1.S16 (GND), CB1.S25 (GND), CB1.S26 (GND), CB1.S35 (GND), CB1.S36 (GND), CB1.S45 (GND), CB1.S46 (GND), CB1.S5 (GND), CB1.S55 (GND), CB1.S56 (GND), CB1.S6 (GND) and 28 more in the pin evidence |
| 1 | IO0 | CB1.S1 (GPIO0), CB1.S2 (GPIO0), CB1.T1 (GPIO0), CB1.T2 (GPIO0) |
| 2 | IO1 | CB1.S3 (GPIO1), CB1.S4 (GPIO1), CB1.T3 (GPIO1), CB1.T4 (GPIO1) |
| 4 | IO2 | CB1.S7 (GPIO2), CB1.S8 (GPIO2), CB1.T7 (GPIO2), CB1.T8 (GPIO2) |
| 5 | IO3 | CB1.S10 (GPIO3), CB1.S9 (GPIO3), CB1.T10 (GPIO3), CB1.T9 (GPIO3) |
| 6 | IO4 | CB1.S11 (GPIO4), CB1.S12 (GPIO4), CB1.T11 (GPIO4), CB1.T12 (GPIO4), CONN1.3 (SDA) |
| 7 | IO5 | CB1.S13 (GPIO5), CB1.S14 (GPIO5), CB1.T13 (GPIO5), CB1.T14 (GPIO5), CONN1.4 (SCL) |
| 9 | IO6 | CB1.S17 (GPIO6), CB1.S18 (GPIO6), CB1.T17 (GPIO6), CB1.T18 (GPIO6) |
| 10 | IO7 | CB1.S19 (GPIO7), CB1.S20 (GPIO7), CB1.T19 (GPIO7), CB1.T20 (GPIO7) |
| 11 | IO8 | CB1.S21 (GPIO8), CB1.S22 (GPIO8), CB1.T21 (GPIO8), CB1.T22 (GPIO8) |
| 12 | IO9 | CB1.S23 (GPIO9), CB1.S24 (GPIO9), CB1.T23 (GPIO9), CB1.T24 (GPIO9) |
| 14 | IO10 | CB1.S27 (GPIO10), CB1.S28 (GPIO10), CB1.T27 (GPIO10), CB1.T28 (GPIO10) |
| 15 | IO11 | CB1.S29 (GPIO11), CB1.S30 (GPIO11), CB1.T29 (GPIO11), CB1.T30 (GPIO11) |
| 16 | IO12 | CB1.S31 (GPIO12), CB1.S32 (GPIO12), CB1.T31 (GPIO12), CB1.T32 (GPIO12) |
| 17 | IO13 | CB1.S33 (GPIO13), CB1.S34 (GPIO13), CB1.T33 (GPIO13), CB1.T34 (GPIO13) |
| 19 | IO14 | CB1.S37 (GPIO14), CB1.S38 (GPIO14), CB1.T37 (GPIO14), CB1.T38 (GPIO14) |
| 20 | IO15 | CB1.S39 (GPIO15), CB1.S40 (GPIO15), CB1.T39 (GPIO15), CB1.T40 (GPIO15) |

## JP2 · Analog signals + Digital I/O

Exposes 3.3V, AD0, AD1, AD2, GND, IO16, IO17 and more · connects to CB1 PICOWBELL_DUALSMTTHM / SW1 RA Tact

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | 3.3V | CB1.S71 (3.3V), CB1.S72 (3.3V), CB1.T71 (3.3V), CB1.T72 (3.3V), CONN1.2 (V+) |
| 10 | AD0 | CB1.S61 (GPIO26/AD0), CB1.S62 (GPIO26/AD0), CB1.T61 (GPIO26/AD0), CB1.T62 (GPIO26/AD0) |
| 9 | AD1 | CB1.S63 (GPIO27/AD1), CB1.S64 (GPIO27/AD1), CB1.T63 (GPIO27/AD1), CB1.T64 (GPIO27/AD1) |
| 7 | AD2 | CB1.S67 (GPIO28/AD2), CB1.S68 (GPIO28/AD2), CB1.T67 (GPIO28/AD2), CB1.T68 (GPIO28/AD2) |
| 13 | GND | CB1.S15 (GND), CB1.S16 (GND), CB1.S25 (GND), CB1.S26 (GND), CB1.S35 (GND), CB1.S36 (GND), CB1.S45 (GND), CB1.S46 (GND), CB1.S5 (GND), CB1.S55 (GND), CB1.S56 (GND), CB1.S6 (GND) and 28 more in the pin evidence |
| 18 | GND | CB1.S15 (GND), CB1.S16 (GND), CB1.S25 (GND), CB1.S26 (GND), CB1.S35 (GND), CB1.S36 (GND), CB1.S45 (GND), CB1.S46 (GND), CB1.S5 (GND), CB1.S55 (GND), CB1.S56 (GND), CB1.S6 (GND) and 28 more in the pin evidence |
| 3 | GND | CB1.S15 (GND), CB1.S16 (GND), CB1.S25 (GND), CB1.S26 (GND), CB1.S35 (GND), CB1.S36 (GND), CB1.S45 (GND), CB1.S46 (GND), CB1.S5 (GND), CB1.S55 (GND), CB1.S56 (GND), CB1.S6 (GND) and 28 more in the pin evidence |
| 8 | GND | CB1.S15 (GND), CB1.S16 (GND), CB1.S25 (GND), CB1.S26 (GND), CB1.S35 (GND), CB1.S36 (GND), CB1.S45 (GND), CB1.S46 (GND), CB1.S5 (GND), CB1.S55 (GND), CB1.S56 (GND), CB1.S6 (GND) and 28 more in the pin evidence |
| 20 | IO16 | CB1.S41 (GPIO16), CB1.S42 (GPIO16), CB1.T41 (GPIO16), CB1.T42 (GPIO16) |
| 19 | IO17 | CB1.S43 (GPIO17), CB1.S44 (GPIO17), CB1.T43 (GPIO17), CB1.T44 (GPIO17) |
| 17 | IO18 | CB1.S47 (GPIO18), CB1.S48 (GPIO18), CB1.T47 (GPIO18), CB1.T48 (GPIO18) |
| 16 | IO19 | CB1.S49 (GPIO19), CB1.S50 (GPIO19), CB1.T49 (GPIO19), CB1.T50 (GPIO19) |
| 15 | IO20 | CB1.S51 (GPIO20), CB1.S52 (GPIO20), CB1.T51 (GPIO20), CB1.T52 (GPIO20) |
| 14 | IO21 | CB1.S53 (GPIO21), CB1.S54 (GPIO21), CB1.T53 (GPIO21), CB1.T54 (GPIO21) |
| 12 | IO22 | CB1.S57 (GPIO22), CB1.S58 (GPIO22), CB1.T57 (GPIO22), CB1.T58 (GPIO22) |
| 1 | VBUS | CB1.S79 (VBUS), CB1.S80 (VBUS), CB1.T79 (VBUS), CB1.T80 (VBUS) |
| 6 | VREF | CB1.S69 (ADC_VREF), CB1.S70 (ADC_VREF), CB1.T69 (ADC_VREF), CB1.T70 (ADC_VREF) |
| 2 | VSYS | CB1.S77 (VSYS), CB1.S78 (VSYS), CB1.T77 (VSYS), CB1.T78 (VSYS) |
| 4 | ~{EN} | CB1.S73 (3.3V_EN), CB1.S74 (3.3V_EN), CB1.T73 (3.3V_EN), CB1.T74 (3.3V_EN) |
| 11 | ~{RESET} | CB1.S59 (/RUN), CB1.S60 (/RUN), CB1.T59 (/RUN), CB1.T60 (/RUN), SW1.2 (S) |
