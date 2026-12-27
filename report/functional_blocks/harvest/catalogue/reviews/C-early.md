# Independent electrical review · C01–C06

Reviewed 120 in-memory partitions with 5,408 pins in 961 blocks. 102 passed, 10 remain partial and 8 need a grouping or classification fix.

Ran inspect and partition for every frozen ID, with inventory and registry writes disabled. Checked source manifest and saved hashes. Expanded Eagle gate, pin and pad mappings and compared multi-terminal sets against original contactrefs, normalized pads and the exported netlist. For six native projects compared schematic text to the converted copy and parsed original PCB pads against exported terminal groups. Recomputed leaf ownership, child membership, ports and displayed edge endpoints. Compared proposed peers on ordered values, symbol, unit, pin and boundary function in a disposable registry. Checked each bus resistor by unit and both terminals. Route data describes whole nets.

Pass covers the reviewed electrical grouping. Partial holds unresolved evidence or device identity. Fix identifies a specific classification or grouping change. Matching risks remain separate. No claim of fitted parts, assembly state, visual review, physical continuity or hardware verification. Native wire interpretation relies on the saved KiCad export. No inspection of jumper polygons or capacitor placement beyond the recorded CAD evidence. Board comparisons include the baseline, Wave B and earlier C01–C06 records, with registry peers checked separately. The in-memory partition may differ from saved reports during the rebuild.

Only 4afe56 had a multi-terminal discrepancy. The converted sheet drops eight IC2 ground contacts. Both OPT4048 boards reconcile after mapping the three original address references. 200 block occurrences cite another board in the registry. 478 occurrences had at least one earlier example with the same local circuit and a different boundary or symbol. These counts can overlap.

Elapsed 452 seconds from 2026-12-26T21:14:57+00:00 to 2026-12-26T21:22:29+00:00. [Pin checks, registry peers, exceptions and matching risks](C-early.json).

## C01

| Board | Electrical grouping | Pins | Findings |
|---|---|---:|---|
| [e59407](../analysis/e59407.json) | pass | 17 | U1 SI7021 · 2 bus resistor sections |
| [4afe56](../analysis/4afe56.json) | partial | 53 | Both Eagle sources assign IC2.5–12 to GND. Converted schematic isolates them. Preserve the conversion discrepancy. DS3231 is the RTC and B1 the backup cell. |
| [8d7372](../analysis/8d7372.json) | pass | 34 | U2 Si7021-A20 · 4 bus resistor sections |
| [a404ce](../analysis/a404ce.json) | pass | 54 | U1 ADXL343 · 4 bus resistor sections |
| [10c146](../analysis/10c146.json) | pass | 39 | U1 APDS-9960 · 4 bus resistor sections |
| [2bc9cd](../analysis/2bc9cd.json) | pass | 32 | U1 ADT7410 · 2 bus resistor sections |
| [9a9482](../analysis/9a9482.json) | pass | 42 | U1 is BME280 in both records. The owner decision on abac98 resolves its BMP280 markings. The ordered sensor and header bindings agree. |
| [11c933](../analysis/11c933.json) | partial | 44 | U1 BME280 value conflicts with BME680 symbol and title. Hold sensor identity. |
| [4db339](../analysis/4db339.json) | pass | 40 | U1 BMP085 · 4 bus resistor sections |
| [c88f3e](../analysis/c88f3e.json) | pass | 35 | U3 BMP180 · 4 bus resistor sections |
| [672d8d](../analysis/672d8d.json) | pass | 44 | R1.A/D serve the bus, B/C bias SA0_XM and SA0_G. |
| [572018](../analysis/572018.json) | pass | 20 | U1 SI1145 · 2 bus resistor sections |
| [90f004](../analysis/90f004.json) | fix | 25 | Review illumination control at Q3 and LED1. Avoid treating the sensor lamp as a generic status light. Q3 gate reaches INT and drain reaches LED1 cathode. R6 biases INT, with no separate series resistor visible. |
| [a43686](../analysis/a43686.json) | fix | 25 | Review illumination control at Q3 and LED1. Avoid treating the sensor lamp as a generic status light. Q3 gate reaches INT and drain reaches LED1 cathode. R6 biases INT, with no separate series resistor visible. |
| [6ffe03](../analysis/6ffe03.json) | pass | 21 | U2 TSL2561 · 2 bus resistor sections |
| [0d8736](../analysis/0d8736.json) | pass | 32 | SJ1 and SJ2 switch the A0 and A1 bias branches. J1 is a terminal block. |
| [ad9943](../analysis/ad9943.json) | pass | 50 | R6.A/B pull the bus to VCC, C/D pull address contacts low. Check ADDR0/ADDR1 order by package pin. |
| [9cdaa2](../analysis/9cdaa2.json) | pass | 57 | R6.A/B pull the bus to VCC, C/D pull address contacts low. Check ADDR0/ADDR1 order by package pin. |
| [717cfa](../analysis/717cfa.json) | pass | 57 | R6.A/B pull the bus to VCC, C/D pull address contacts low. Check ADDR0/ADDR1 order by package pin. |
| [2f9043](../analysis/2f9043.json) | pass | 44 | IC1 INA260 · 2 bus resistor sections |

## C02

| Board | Electrical grouping | Pins | Findings |
|---|---|---:|---|
| [b300ea](../analysis/b300ea.json) | pass | 56 | U1 MCP9600 · 2 bus resistor sections |
| [8c38e5](../analysis/8c38e5.json) | pass | 56 | R2.A/B pull A0 and A1 low, C biases SENB, D is isolated. |
| [e23dff](../analysis/e23dff.json) | pass | 53 | U1 MMA8451 · 4 bus resistor sections |
| [267362](../analysis/267362.json) | pass | 48 | U$18 MPR_SERIES_I2C_PRESSURE · 4 bus resistor sections |
| [acd6e5](../analysis/acd6e5.json) | pass | 49 | R3.A reaches SJ1 and D1, B/C pull SCL/SDA to VCC, D biases ADDR to 3.3V. |
| [5ccc33](../analysis/5ccc33.json) | pass | 26 | U1 SHT31-DIS · 2 bus resistor sections |
| [bcd36b](../analysis/bcd36b.json) | pass | 46 | R5.A pulls ADDR low, B/C are bus pulls and D biases reset. |
| [939e98](../analysis/939e98.json) | pass | 50 | X1 SHT4X_ · 4 bus resistor sections |
| [1fc662](../analysis/1fc662.json) | pass | 50 | X1 SHT41 · 4 bus resistor sections |
| [dc1e87](../analysis/dc1e87.json) | pass | 51 | X reference is the bus IC. Exclude it from generic contacts and reassess nearby capacitors. |
| [b7ddcd](../analysis/b7ddcd.json) | pass | 59 | U1 STHS34PF80TR · 4 bus resistor sections |
| [a39afc](../analysis/a39afc.json) | pass | 40 | U1 SI1145 · 4 bus resistor sections |
| [7970c5](../analysis/7970c5.json) | fix | 47 | Review illumination control at Q3 and LED1. Avoid treating the sensor lamp as a generic status light. Q3 uses LED_EN and R5 is TBD. Exclude fitted LED current and generic activity claims. |
| [dab711](../analysis/dab711.json) | pass | 53 | Keep the TMAG5273 A1 and A2 device variants distinct. |
| [d4ce5a](../analysis/d4ce5a.json) | pass | 53 | Keep the TMAG5273 A1 and A2 device variants distinct. |
| [b4a2c7](../analysis/b4a2c7.json) | pass | 42 | X reference is the bus IC. Exclude it from generic contacts and reassess nearby capacitors. R3.A is address bias, B interrupt bias and C/D bus bias. |
| [fde482](../analysis/fde482.json) | pass | 44 | X reference is the bus IC. Exclude it from generic contacts and reassess nearby capacitors. R3.A is address bias, B interrupt bias and C/D bus bias. |
| [e17050](../analysis/e17050.json) | pass | 53 | U1 TSL2591 · 4 bus resistor sections |
| [9edf97](../analysis/9edf97.json) | pass | 35 | U1 TSL2591 · 4 bus resistor sections |
| [aee917](../analysis/aee917.json) | pass | 55 | U3 VCNL4040M3OE · 4 bus resistor sections |

## C03

| Board | Electrical grouping | Pins | Findings |
|---|---|---:|---|
| [6bf0fa](../analysis/6bf0fa.json) | pass | 21 | U1 VEML6070 · 2 bus resistor sections |
| [e8b92a](../analysis/e8b92a.json) | pass | 34 | U$12 VEML6075 · 4 bus resistor sections |
| [b36a90](../analysis/b36a90.json) | pass | 34 | IC1 VEML7700 · 4 bus resistor sections |
| [6fb5e4](../analysis/6fb5e4.json) | pass | 52 | IC1 VEML7700 · 4 bus resistor sections |
| [e4bd50](../analysis/e4bd50.json) | pass | 50 | U1 VL53L0X · 4 bus resistor sections |
| [43ac18](../analysis/43ac18.json) | pass | 50 | U1 VL6180X · 4 bus resistor sections |
| [0d90bf](../analysis/0d90bf.json) | pass | 27 | U1 TMP006AIYZFR · 2 bus resistor sections |
| [581591](../analysis/581591.json) | pass | 39 | U1 LIGHT_TSL2561 · 4 bus resistor sections |
| [a02a5f](../analysis/a02a5f.json) | pass | 40 | U3 TSL2561 · 4 bus resistor sections |
| [76e92a](../analysis/76e92a.json) | pass | 18 | U1 TSL2561 · 2 bus resistor sections |
| [95a41b](../analysis/95a41b.json) | pass | 32 | U1 VCNL4000-GS08 · 2 bus resistor sections |
| [1edd22](../analysis/1edd22.json) | pass | 34 | U1 VCNL4010 · 2 bus resistor sections |
| [55b432](../analysis/55b432.json) | pass | 28 | CIO0 is a 0.1uF capacitor across VCC and GND. Avoid inferring installed bus bias from the port alone. |
| [970b77](../analysis/970b77.json) | pass | 24 | U1 APDS-9301 · 2 bus resistor sections |
| [7e9199](../analysis/7e9199.json) | pass | 25 | U1 BMP085 · 2 bus resistor sections |
| [14f250](../analysis/14f250.json) | pass | 39 | U2 CCS811 · 2 bus resistor sections |
| [69f007](../analysis/69f007.json) | fix | 23 | TMP1021:1 symbol suffix yields tmp10211. Use the TMP102 family and verify ADD0 at JP2. |
| [b6a500](../analysis/b6a500.json) | fix | 45 | Check U3 separately from U1, with both motion sensor supplies and local returns. ADXL3451:1 symbol suffix yields adxl34511. Use the ADXL345 family. |
| [6b6528](../analysis/6b6528.json) | pass | 49 | U2 LSM6DS3 · 2 bus resistor sections |
| [9edaa5](../analysis/9edaa5.json) | pass | 42 | U2 MMA8452Q · 2 bus resistor sections |

## C04

| Board | Electrical grouping | Pins | Findings |
|---|---|---:|---|
| [408fd1](../analysis/408fd1.json) | pass | 50 | U1 MLX90393_MAGNETOMETER · 2 bus resistor sections |
| [abdced](../analysis/abdced.json) | pass | 40 | U2 VCNL4040 · 2 bus resistor sections |
| [58e346](../analysis/58e346.json) | pass | 29 | U1 VEML6075 · 2 bus resistor sections |
| [f87bba](../analysis/f87bba.json) | pass | 38 | U1 SGP40 · 2 bus resistor sections |
| [5be4aa](../analysis/5be4aa.json) | pass | 51 | U1 LSM9DS1 · 2 bus resistor sections |
| [748e43](../analysis/748e43.json) | pass | 33 | U1 APDS-9960 · 2 bus resistor sections |
| [363d95](../analysis/363d95.json) | pass | 40 | U1 VEML6030 · 2 bus resistor sections |
| [c26c82](../analysis/c26c82.json) | pass | 38 | U1 BME280 · 2 bus resistor sections |
| [522cc1](../analysis/522cc1.json) | fix | 25 | SJ1 centre pin 2 is VDDIO. SJ2 is the optional VDD link. Keep rail domains separate. |
| [6d421f](../analysis/6d421f.json) | pass | 44 | Eagle 0X44, 0X45, 0X46 correspond to UNK0X44, UNK0X45, UNK0X46. Pad 1 is ADDR. Pad 2 goes to GND, resistor bias and SDA respectively. LED0 is the series jumper. |
| [b0346a](../analysis/b0346a.json) | pass | 44 | Eagle 0X44, 0X45, 0X46 correspond to UNK0X44, UNK0X45, UNK0X46. Pad 1 is ADDR. Pad 2 goes to GND, resistor bias and SDA respectively. LED0 is the series jumper. |
| [ffc22d](../analysis/ffc22d.json) | pass | 30 | U1 HMC5883LSMD · 2 bus resistor sections |
| [b2ff66](../analysis/b2ff66.json) | pass | 19 | Avoid inferring installed bus bias from the port alone. |
| [da8f7d](../analysis/da8f7d.json) | pass | 43 | U1 LIS3DH · 2 bus resistor sections |
| [4ccd4a](../analysis/4ccd4a.json) | pass | 45 | LED0 is a two-pad jumper in the indicator return path. |
| [900173](../analysis/900173.json) | pass | 43 | U1 MPR Series · 2 bus resistor sections |
| [ff180b](../analysis/ff180b.json) | pass | 39 | LED0 is a two-pad jumper in the indicator return path. |
| [f5b026](../analysis/f5b026.json) | pass | 51 | U1 BMP581 · 2 bus resistor sections |
| [6baba4](../analysis/6baba4.json) | pass | 42 | U1 BMP581 · 2 bus resistor sections |
| [84e4f3](../analysis/84e4f3.json) | pass | 43 | U1 LPS28DFW · 2 bus resistor sections |

## C05

| Board | Electrical grouping | Pins | Findings |
|---|---|---:|---|
| [31610c](../analysis/31610c.json) | partial | 36 | Check SCD40 and SCD41 variant identity separately from the shared SCD40/1 family. The shared U1 value SCD40/1 supports family-level grouping only. |
| [a4c0ba](../analysis/a4c0ba.json) | partial | 36 | Check SCD40 and SCD41 variant identity separately from the shared SCD40/1 family. The shared U1 value SCD40/1 supports family-level grouping only. |
| [76ee3e](../analysis/76ee3e.json) | pass | 49 | U1 VL53L4CD · 2 bus resistor sections |
| [9fceb1](../analysis/9fceb1.json) | pass | 46 | U1 BMA400 · 2 bus resistor sections |
| [266e44](../analysis/266e44.json) | pass | 39 | U1 LPS28DFW · 2 bus resistor sections |
| [b68908](../analysis/b68908.json) | pass | 41 | U1 ZMOD4450 Refrigeration Gas Sensor · 2 bus resistor sections |
| [b8811a](../analysis/b8811a.json) | partial | 29 | U1 T5400 differs from T5403 in title. |
| [ae3aed](../analysis/ae3aed.json) | pass | 42 | U1 TMP102 · 2 bus resistor sections |
| [19b5cc](../analysis/19b5cc.json) | pass | 27 | U1 TSL2561FN · 2 bus resistor sections |
| [1d46a3](../analysis/1d46a3.json) | pass | 41 | U1 H3LIS331DL · 2 bus resistor sections |
| [e5d0f9](../analysis/e5d0f9.json) | pass | 26 | Avoid inferring installed bus bias from the port alone. |
| [2bef46](../analysis/2bef46.json) | partial | 50 | Check both bias domains of Q1/Q2 and the selectable bus pull-ups. U3 value and symbol say 3.3V while pin 5, both FET gates and local pulls use 2.8V. Resolve output option from design evidence. |
| [63b72e](../analysis/63b72e.json) | pass | 65 | U1 LSM9DS0 · 2 bus resistor sections |
| [473c61](../analysis/473c61.json) | pass | 46 | U1 TMP117 · 2 bus resistor sections |
| [2f1276](../analysis/2f1276.json) | pass | 27 | U1 TMP006 · 2 bus resistor sections |
| [0cc5a5](../analysis/0cc5a5.json) | fix | 42 | MPU-6050-1 becomes mpu60501. Keep MPU6050 with AUX_SDA and AUX_SCL distinct from the host bus. |
| [c5865a](../analysis/c5865a.json) | pass | 39 | U1 VEML6070 · 2 bus resistor sections |
| [a23334](../analysis/a23334.json) | pass | 43 | K2 and K4 easyC use SCL on 1 and SDA on 2. R5 shunt bridges IN+ and IN-. |
| [4dc7a7](../analysis/4dc7a7.json) | fix | 51 | U1 CS0 reaches TO_CAP_PLATE via R6. Keep the capacitive input as primary function over interface. |
| [07ceee](../analysis/07ceee.json) | pass | 47 | U1 LIS3DH · 2 bus resistor sections |

## C06

| Board | Electrical grouping | Pins | Findings |
|---|---|---:|---|
| [9631b4](../analysis/9631b4.json) | pass | 39 | U1 VEML7700-TT · 2 bus resistor sections |
| [7a27aa](../analysis/7a27aa.json) | pass | 49 | U3 SHT40, U2 STCC4 · 2 bus resistor sections |
| [90e492](../analysis/90e492.json) | pass | 36 | U3 SFA40 · 2 bus resistor sections |
| [95a7a2](../analysis/95a7a2.json) | partial | 64 | DPS310 title conflicts with BMP280_COMBO on U1. Equal terminal groups cannot establish fitted device equivalence. |
| [69bc24](../analysis/69bc24.json) | pass | 75 | R1.A serves the LED, B and C reach CS_3V with C tied at both ends, D pulls SDO low. |
| [43f33f](../analysis/43f33f.json) | partial | 75 | U1 ADXL343 markings disagree with ADXL375 title. Hold sensor reuse with 69bc24. R1.A serves the LED, B and C reach CS_3V with C tied at both ends, D pulls SDO low. |
| [217b5a](../analysis/217b5a.json) | pass | 57 | U3 APDS-9960 · 4 bus resistor sections |
| [3f3a63](../analysis/3f3a63.json) | pass | 59 | U1 APDS9999 · 4 bus resistor sections |
| [f6ed41](../analysis/f6ed41.json) | pass | 62 | X reference is the bus IC. Exclude it from generic contacts and reassess nearby capacitors. |
| [0d1b47](../analysis/0d1b47.json) | pass | 81 | R4.A/B pull address contacts low, C feeds a jumper branch, D has no net. U2 is AS7331-AQFT. |
| [a2f44d](../analysis/a2f44d.json) | partial | 64 | X reference is the bus IC. Exclude it from generic contacts and reassess nearby capacitors. X1 AS7343 value differs from AS7341 symbol. Pulls use 1.8V internally. LED1 reaches LDR. Keep illumination distinct from status. |
| [c22a1f](../analysis/c22a1f.json) | pass | 61 | IC1 BH1750 · 4 bus resistor sections |
| [712b5c](../analysis/712b5c.json) | pass | 67 | IC1 BMP580 · 4 bus resistor sections |
| [ef5e47](../analysis/ef5e47.json) | pass | 67 | IC1 BMP581 · 4 bus resistor sections |
| [527216](../analysis/527216.json) | pass | 66 | U2 BMP585 · 4 bus resistor sections |
| [6dc38a](../analysis/6dc38a.json) | pass | 74 | U$2 BNO055 · 4 bus resistor sections |
| [96da05](../analysis/96da05.json) | pass | 92 | R3.A serves the LED. B, C and D bias I2CADDR, PS0 and PS1. |
| [f03a49](../analysis/f03a49.json) | pass | 91 | U1 BMP280, U$5 IC1 · 2 bus resistor sections |
| [768ce9](../analysis/768ce9.json) | pass | 114 | Separate R2.D LED from boot and PS options. R3.A is tied to GND at both ends, B biases MOSI, C/D the bus. R4.A/B bias CS and RST, C/D the external bus. |
| [b56a90](../analysis/b56a90.json) | partial | 69 | X reference is the bus IC. Exclude it from generic contacts and reassess nearby capacitors. X1 ENS161 value differs from ENS160 symbol. Check VCC, 1.8V and 3.3V individually. |
