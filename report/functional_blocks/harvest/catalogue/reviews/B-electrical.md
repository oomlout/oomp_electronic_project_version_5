# Wave B electrical review

Accepted all 20 electrical partitions and their design decisions. The 111 block occurrences comprise 83 new designs and 28 reuses. Verified 1097 pins, 259 multi-terminal groups and 109 diagram links.

Reviewed all 20 frozen Wave B proposals against the 10 baseline designs and earlier B occurrences in queue order. Checked source manifests and saved evidence hashes, MCP input fingerprints and single-page sheet exports. Compared numbered endpoint sets for every multi-terminal group against original PCB contacts and exported pads. Expanded Eagle gate connections to all pads. For native KiCad, compared original and converted schematic text, checked source references and used the KiCad export for wire interpretation. Recomputed leaf ownership by reference, unit and pin, all ports and displayed edge endpoints. Compared role values, pin order, external loads and exceptions before accepting reuse.

Independent agent review of electrical evidence. No hardware tests, assembly approval, continuity, ratings, firmware behaviour or visual sign-off. Multi-terminal counts exclude isolated pins and empty nets. New and reuse counts are occurrences. A prior example names an equivalent circuit and may differ from the original ID reservation. Reuse applies only inside the stated circuit boundary.

The first pure Python YAML read failed on an unquoted question mark in abac98. The C loader read the original. After the lead corrected the label the first analysis digest was stale. The regenerated proposal hash and owner decision now agree. The MQ display repeated D1 and R6. Rechecked one authored LED child on each board after the fix. The initial digest check also used a file hash in place of the MCP input fingerprint. The corrected check used the exporter fingerprint on all 20 boards.

Measured review interval from 2026-12-26 20:54:45 to 21:01:33 UTC, 407.8 seconds. Timing starts after guide reading. [Machine-readable checks, aliases, hashes and block decisions](B-electrical.json).

## B01

### [abac98](../analysis/abac98.json) · 42 pins · 10 groups

**Electrical partition accepted.** JP2.4 and .6 reach U1.4 and .3 through Q3 and Q4. D2 anode reaches U1.2, cathode JP2.7. R4 biases the direct SDO contact. U2 IN and EN share 5.0V.

**Design reuse accepted.** New designs B1, B2, B3, B4, B5. Separate discrete translators and the diode without a CS pull-up from the QT versions. B4 is the reference for 4cad27.

**Limits.** Owner confirms BME280 and a footprint ID error. Preserve original BMP280 title and silk. CSB bias and fitted package remain unverified.

### [18cbbd](../analysis/18cbbd.json) · 64 pins · 11 groups

**Electrical partition accepted.** Q2 drains 6 and 3 face VCC-side contacts. Sources 1 and 4 reach U1.4 and .3. R3 provides four 10 kΩ branches. D2 and R5 bias CS separately from SJ1 and R4 on SDO.

**Design reuse accepted.** New designs B3. Reuse B1 from d42e21.B1, B2 from d42e21.B2, B4 from d42e21.B4, B5 from d42e21.B5, B6 from d42e21.B6. B3 uses the BMP280_COMBO and C1.

**Limits.** U1 selection and SJ1 state remain open. C1 placement supports bypass. Four QT mounting terminals have no net.

### [a733a2](../analysis/a733a2.json) · 57 pins · 12 groups

**Electrical partition accepted.** U3.2 is tied high. U2.2 and .7 have opposite reset and wake bias. J2 exposes both and interrupt. JP1.3 and .1 feed R13 SDA and R14 SCL.

**Design reuse accepted.** New designs B2, B3, B5, B7. Reuse B1 from a1aca7.B1, B4 from a1aca7.B4, B6 from a733a2.B3. B1 and B4 match a1aca7. B3 and B6 share a 100 kΩ pull-up and ground strap with different loads. Keep the two sensor circuits and J2 distinct.

**Limits.** Treat both address links and JP1 as nominal options. Preserve AUX isolation and unmatched sensors.

### [1c73f5](../analysis/1c73f5.json) · 50 pins · 8 groups

**Electrical partition accepted.** Q2A and Q2B separate the two host lines from IC1. R3A through D provide 4.7 kΩ pulls. C1 spans the sensor supply, while D1 takes current via R1 from 3.3V.

**Design reuse accepted.** New designs B1, B2, B3. Reuse B4 from d42e21.B4, B5 from d42e21.B5. The five-pin header, 4.7 kΩ array and single sensor capacitor distinguish B1 through B3.

**Limits.** Check IC1 fit and printed address. Four mounting pins have null nets. Local decoupling is inferred.

### [4c5606](../analysis/4c5606.json) · 31 pins · 7 groups

**Electrical partition accepted.** J2, J4 and J3 connect directly to U1. JP1.2 takes 3.3V with SDA via R1 on pad 3 and SCL via R2 on pad 1. C1 and C2 are parallel.

**Design reuse accepted.** New designs B2, B4. Reuse B1 from a1aca7.B1, B3 from fc6419.B4. Reuse Qwiic B1 and the BMP384 2.2 kΩ pull-up pair after allowing only the matched R2 reversal. B2 has two capacitors and B4 has no LED link.

**Limits.** Sheet and board revisions differ. Check 110DEG part and link copper. NC mounting pads are outside the symbol.

## B02

### [12d373](../analysis/12d373.json) · 92 pins · 14 groups

**Electrical partition accepted.** Both sensors take translated clock and data. R1A feeds D1, R1B biases ADAG, R1C biases ADM and R1D pins 4 and 5 float. C4 is on CAP. INT2 is a singleton.

**Design reuse accepted.** New designs B3, B4, B5, B6, B7, B8. Reuse B1 from 6afc22.B1, B2 from d42e21.B2. B1 matches 6afc22 with interrupt on pin 6. B2 also reuses the 10 kΩ translator. B6 adds C1, and the array LED uses pins 1 and 8.

**Limits.** C1 output and C5 local roles follow placement. Check ICs, R1 and straps. IC2 pad 14 has no symbol pin.

### [43ba0d](../analysis/43ba0d.json) · 32 pins · 7 groups

**Electrical partition accepted.** IC1 pins 12, 10 and 8 reach JP2.6, .5 and .4 with C4, C3 and C2 to ground. ST reaches pin 7. IC2 EN shares VIN.

**Design reuse accepted.** New designs B1, B2, B3. The XYZ and ST header has different signal roles from the seven-position serial sensor header.

**Limits.** ADXL33X and LP298XS do not resolve exact variants. Six pads have no schematic pins.

### [8309b6](../analysis/8309b6.json) · 11 pins · 4 groups

**Electrical partition accepted.** R1 feeds U1.1 from VCC through 100 Ω. U1.2 and .4 return to ground. R2 pulls U1.3 and JP1.2 up through 10 kΩ.

**Design reuse accepted.** New designs B1, B2. B1 establishes the three-contact analog binding also used on aa77f9. B2 is a separate emitter and collector network.

**Limits.** Sensor suffix, supply and analog range require confirmation.

### [fa6d88](../analysis/fa6d88.json) · 74 pins · 13 groups

**Electrical partition accepted.** ADR and I2C map to ADR0 and I2C0. R6 feeds pins 5 and 31 with C2 and C4. J7 carries CS and SDO. J1 takes interrupts. SDA uses I2C0.1.

**Design reuse accepted.** New designs B2, B3, B4, B6. Reuse B1 from a1aca7.B1, B5 from a1aca7.B5. B1 reuses Qwiic. B5 matches a1aca7 after reversing only R5. B4 swaps jumper ends relative to a733a2, so keep a separate design.

**Limits.** Leave 21 generated unconnected pins separate. C2 remains a candidate. Converted link gaps preclude assuming continuity.

### [aa77f9](../analysis/aa77f9.json) · 20 pins · 5 groups

**Electrical partition accepted.** U2 cathode feeds U1.4. R1 and C2 run to the R2 and R3 junction. R2 runs to AOUT, R3 to ground. U1.3 is grounded.

**Design reuse accepted.** New designs B2, B3. Reuse B1 from 8309b6.B1. Both matched headers bind power, analog output and ground to pins 1, 2 and 3. Separate the photodiode and amplifier.

**Limits.** Check both packages and ground fill. The 5.0V net is a label, not a rating.

## B03

### [8a0ace](../analysis/8a0ace.json) · 33 pins · 6 groups

**Electrical partition accepted.** U1.4 and .6 share AO with R1, C1 and U2.3. R2 wiper drives U2.2. R3 pulls D0 high. D0 reaches K1.3 and R4 then D1.

**Design reuse accepted.** New designs B1, B2, B3, B4. New analog comparator and header. MQ load and D0 LED become reusable circuits even though the following boards change the driver.

**Limits.** MQ-X assembly and R2 remain uncertain. Keep U2.5 through .7 isolated.

### [4bd1af](../analysis/4bd1af.json) · 80 pins · 19 groups

**Electrical partition accepted.** U2.4 to .3 carries SCL and .1 to .6 carries SDA. JP2 and JP1 feed the 3V3 and 5V pull-ups. L1 reaches U3 SW. U4 reads A0 on PA5 and drives D0 on PA4.

**Design reuse accepted.** New designs B1, B2, B3, B4, B6, B7. Reuse B5 from 8a0ace.B2, B8 from 8a0ace.B4. AO becomes A0 and D0 now comes from U4. Six new supporting circuits.

**Limits.** Retain six candidates. K1 and K3 measure 1.00 mm versus 1.25 mm. C1 to C3 use 0805C versus 0603. K4 has three ground straps versus DPDT. Verify jumper cuts and MQ variant.

### [5aa5b4](../analysis/5aa5b4.json) · 80 pins · 19 groups

**Electrical partition accepted.** K1 and K3 share SCL, SDA and 3V3 with repeated grounded shield pads. U4.9 and .8 face SCL5 and SDA5. ADD1 to ADD3 take K4.1, .3 and .5. UPDI reaches K2.2.

**Design reuse accepted.** Reuse B1 from 4bd1af.B1, B2 from 4bd1af.B2, B3 from 4bd1af.B3, B4 from 4bd1af.B4, B5 from 8a0ace.B2, B6 from 4bd1af.B6, B7 from 4bd1af.B7, B8 from 8a0ace.B4. All eight circuits and placement keys match 4bd1af. Original PCB, schematic and project hashes also match. Preserve both project IDs.

**Limits.** Retain the same six candidate downgrades. Measured 1.00 mm contact pitch, 0805C footprints and three ground straps independently agree. Assembly remains unverified.

### [3530cc](../analysis/3530cc.json) · 53 pins · 16 groups

**Electrical partition accepted.** U1 maps to LIS3DH and JP1 to JP3 map to I2C_EN, I2C_ADDR and VDD_IO_3V3. J1 carries the serial bus, J2 both rails and three ADC inputs. R3 and R2 pull via JP1 to +3V3.

**Design reuse accepted.** New designs B1, B2, B3, B4, B5, B6. The optional SA0 pull-up, split supplies and open 10 kΩ pair differ from the Qwiic circuits.

**Limits.** Separate VDD_IO until JP3 is verified. Header symbols and footprint descriptions differ. Check C1 and all three links.

### [af098b](../analysis/af098b.json) · 38 pins · 8 groups

**Electrical partition accepted.** J1.2, .12 and .8 reach IC1.20, .18 and .17 with independent VDD pulls. SPI clock and data reach pins 19, 24 and 21. Three capacitors share VDD and GND.

**Design reuse accepted.** New designs B1, B2, B3, B4. Control bias and parallel bypass have separate functions.

**Limits.** Source marked untested. IC1.33 is an unassigned PCB-only exposed pad. Verify J1.10 key, VDD and fitted package.

## B04

### [59779d](../analysis/59779d.json) · 106 pins · 33 groups

**Electrical partition accepted.** U1.7 and .8 flank grounded Q1.2. S1 grounds reset and C2 couples DTR. R1 and R3 tie A4 and A5 to VCC. SJ1 separates U2 OUT and LED1 from VCC. D3 follows SCK.

**Design reuse accepted.** New designs B1, B2, B3, B4, B5, B6, B7, B8, B9, B10. The controller, breakout headers, resonator and reset path support the MCU breakout classification. JP1.1 carries DTR and .4 VCC. Keep this serial header separate from aa39e5.

**Limits.** Verify SJ1, rails, Q1 frequency and optional resistors. JP1.5 is grounded. Do not infer populated values.

### [35ae98](../analysis/35ae98.json) · 30 pins · 7 groups

**Electrical partition accepted.** IC2 P$5 drives L1. R2 runs output to FB with C4 across it. R3 returns FB to ground. R1 links VIN and EN. D1 anode shares PGOOD with R4 to VIN.

**Design reuse accepted.** New designs B1, B2, B3, B4. Preserve the PGOOD connection as a third LED circuit port and the feedforward divider as its own block.

**Limits.** R2 is a candidate. Verify fitted IC2, L1 and conflicting ratings. No output performance inferred.

### [aa39e5](../analysis/aa39e5.json) · 84 pins · 26 groups

**Electrical partition accepted.** X2.A5 and B5 have separate 5.1 kΩ returns. IC1.7 takes VBUS and .8 takes R6 and R5 sense. GPIO0 and GPIO1 reach LED cathodes. JP1.6 is RTS and JP2.6 is DTR.

**Design reuse accepted.** New designs B1, B2, B3, B4, B5, B6. Both CC branches, VBUS divider, two LED branches and UART boundary distinguish the bridge from prior examples.

**Limits.** Check 3.45V annotation, CP2014VREG on pin 16 and PCB-only pad 10. X2 remains a candidate.

### [69ca77](../analysis/69ca77.json) · 46 pins · 14 groups

**Electrical partition accepted.** JP2.1, .7 and .4 reach U1.23, .15 and .19. Each motor output pairs two pins. JP1.7 feeds VCC and .8 VM. C2 is on VCC, C1 and C3 on VM.

**Design reuse accepted.** New designs B1, B2, B3, B4, B5. Preserve different control and output pinouts despite identical header values. Separate logic and motor bypass.

**Limits.** Verify header geometry, U1, polarized C3 and ratings. Net assignments do not establish manufacturability.

### [4cad27](../analysis/4cad27.json) · 74 pins · 20 groups

**Electrical partition accepted.** U3 buffers six controls and data lines. U$2 and CN1 share translated clock and MOSI with separate selects. CN1.7 returns directly to JP1.5. IC5.2 reaches U3.11. R5 joins LED_K to Q1 collector.

**Design reuse accepted.** New designs B1, B2, B3, B5, B6, B7. Reuse B4 from abac98.B4. B4 matches abac98 with EN on input and 10 µF on each rail. Six new designs retain card return, reset and backlight boundaries.

**Limits.** C3 is drawn at CN1 but placed near U3. Verify IC5, panel, reset drive and PCB-only U$2.4 and U3.13 and .16.
