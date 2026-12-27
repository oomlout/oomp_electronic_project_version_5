# Wave C electrical review, C07–C12

Of 102 boards, 68 passed the scoped checks, 32 have partial evidence and 2 need corrections. Reviewed 7427 pins in 1401 blocks and 1536 multi-terminal groups.

Independent electrical review of C07 through C12 only. Pass covers the recorded terminal membership and provisional local circuit comparison. First occurrences have no verified peer in this scope. No acceptance of final IDs, cross-batch reuse outside this scope, assembled links, routed continuity, operating conditions, component fit or visual inspection.

Used inventory with ledger writes suppressed, inspect(row) and partition(row, seen, decision) in the repository environment. Checked saved netlist ownership, shared ports, diagram links and pad groups. Expanded original Eagle gates to pads and read contactrefs. Compared native KiCad schematic text to original_converted and read original PCB pad assignments. Used exported connectivity for KiCad wire interpretation. Compared multi-terminal groups without NC or singletons. Replayed registry.allocate on copies with an empty in-memory registry in queue order. Rechecked ordered role values, symbols, pin numbers, names and boundary nets for matching occurrences. Preserved issue and unresolved isolation. No registry writes.

Review interval 2026-12-26T21:15:27.678+00:00 to 2026-12-26T21:21:44.684+00:00. Only registry code changed during the second partition run. It was loaded separately for comparison. The initial alias lookup failed for 489b92 J10. Retried with the missing alias explicit. Partition hashes cover in-memory JSON before allocation, not later publication.

Within this set 415 occurrences matched an earlier local circuit, 139 were isolated and 847 were first occurrences. The [per-board record](C-late.json) gives reference sets, ordered comparison hashes, bus and supply terminals, source warnings and timings.

## Dispositions

| Batch | Board | Partition | Reuse | Observation |
| --- | --- | --- | --- | --- |
| C07 | [ddf756](../analysis/ddf756.json) | pass | pass | See numbered bus and rail groups. |
| C07 | [b879c5](../analysis/b879c5.json) | pass | pass | See numbered bus and rail groups. |
| C07 | [bc601f](../analysis/bc601f.json) | partial | partial | U$21 compound source name MPU-9250_ICM20948. Q2/R2 span INT and SDO/ADR on two domains. |
| C07 | [cce162](../analysis/cce162.json) | pass | pass | See numbered bus and rail groups. |
| C07 | [e84a77](../analysis/e84a77.json) | pass | pass | See numbered bus and rail groups. |
| C07 | [02dfe8](../analysis/02dfe8.json) | pass | pass | R1.A biases LED, B/C bias ADAG and ADM, D ties both ends to ADM. |
| C07 | [17f708](../analysis/17f708.json) | partial | partial | LIS331 title and U1 LIS3DHTR conflict. |
| C07 | [fe1d7b](../analysis/fe1d7b.json) | pass | pass | See numbered bus and rail groups. |
| C07 | [1a6905](../analysis/1a6905.json) | pass | pass | See numbered bus and rail groups. |
| C07 | [f3e8f8](../analysis/f3e8f8.json) | pass | pass | See numbered bus and rail groups. |
| C07 | [674634](../analysis/674634.json) | partial | partial | LSM6DSOW value, LSM6DS3 symbol. |
| C07 | [bd401d](../analysis/bd401d.json) | pass | pass | See numbered bus and rail groups. |
| C07 | [4f4917](../analysis/4f4917.json) | pass | pass | See numbered bus and rail groups. |
| C07 | [415090](../analysis/415090.json) | pass | pass | See numbered bus and rail groups. |
| C07 | [5e5245](../analysis/5e5245.json) | pass | pass | See numbered bus and rail groups. |
| C07 | [bab5bb](../analysis/bab5bb.json) | pass | pass | See numbered bus and rail groups. |
| C07 | [24598f](../analysis/24598f.json) | pass | pass | See numbered bus and rail groups. |
| C07 | [0f9569](../analysis/0f9569.json) | pass | pass | See numbered bus and rail groups. |
| C07 | [6609c1](../analysis/6609c1.json) | partial | partial | JP2 exposes the translated bus on pins 8 and 10. Sensor absent from schematic as standalone IC. IC1 5.0V and flying capacitor. |
| C07 | [d63727](../analysis/d63727.json) | partial | partial | QMC5883P value, MMC5883MA symbol. |
| C08 | [b9d961](../analysis/b9d961.json) | pass | pass | SJ1 selects pull-up feed, SJ2 sensor feed. SJ3 between D1 and R1. |
| C08 | [30c6a1](../analysis/30c6a1.json) | pass | pass | SJ1 selects pull-up feed, SJ2 sensor feed. SJ3 between D1 and R1. |
| C08 | [87b53c](../analysis/87b53c.json) | partial | partial | SGP40 value uses SGP30 symbol. |
| C08 | [72b0b1](../analysis/72b0b1.json) | partial | partial | SGP41 value uses SGP30 symbol. |
| C08 | [fa909c](../analysis/fa909c.json) | partial | partial | U1 value SPA06-003 uses BMP280_COMBO library symbol. |
| C08 | [59069a](../analysis/59069a.json) | partial | partial | TCS3430 title differs from TCS34303 value. |
| C08 | [8cf001](../analysis/8cf001.json) | partial | partial | LED1 LDR to VCC. X1 value TCS3448 uses AS7341 symbol. |
| C08 | [bd32da](../analysis/bd32da.json) | pass | pass | See numbered bus and rail groups. |
| C08 | [fd5ccb](../analysis/fd5ccb.json) | pass | pass | See numbered bus and rail groups. |
| C08 | [b5e3d2](../analysis/b5e3d2.json) | pass | pass | See numbered bus and rail groups. |
| C08 | [e418fa](../analysis/e418fa.json) | pass | pass | R3.A LED via SJ1, B and C bus, D INT. Mixed package separated from LED. |
| C08 | [15c4c0](../analysis/15c4c0.json) | pass | pass | See numbered bus and rail groups. |
| C08 | [abc78d](../analysis/abc78d.json) | pass | pass | See numbered bus and rail groups. |
| C08 | [dbf220](../analysis/dbf220.json) | partial | partial | VL53L0X value and symbol conflict with project title. Avoid device reuse by title. |
| C08 | [23ceca](../analysis/23ceca.json) | partial | partial | VL53L0X value and symbol conflict with project title. Avoid device reuse by title. |
| C08 | [98841a](../analysis/98841a.json) | partial | partial | VL53L0X value and symbol conflict with project title. Avoid device reuse by title. |
| C08 | [188ece](../analysis/188ece.json) | partial | partial | U1 VL53L0X project variant held by identity rule. Verify part identity before reuse. |
| C08 | [8bb123](../analysis/8bb123.json) | partial | partial | VL53L5CX title and VL53LC5 value conflict. |
| C08 | [406e63](../analysis/406e63.json) | partial | partial | VL53L7CX value, VL53LC5 symbol. |
| C08 | [f81140](../analysis/f81140.json) | pass | pass | See numbered bus and rail groups. |
| C09 | [cc8a6e](../analysis/cc8a6e.json) | partial | partial | L3GD20 value uses GYRO_L3G2400D symbol. |
| C09 | [dc82e3](../analysis/dc82e3.json) | partial | partial | L3GD20 value uses GYRO_L3G2400D symbol. |
| C09 | [06265c](../analysis/06265c.json) | pass | pass | See numbered bus and rail groups. |
| C09 | [bd17f2](../analysis/bd17f2.json) | pass | pass | See numbered bus and rail groups. |
| C09 | [130393](../analysis/130393.json) | pass | pass | See numbered bus and rail groups. |
| C09 | [956f3b](../analysis/956f3b.json) | pass | pass | See numbered bus and rail groups. |
| C09 | [aa717a](../analysis/aa717a.json) | pass | pass | See numbered bus and rail groups. |
| C09 | [f4dc2d](../analysis/f4dc2d.json) | partial | partial | AK9753 value uses AK9750 symbol. |
| C09 | [b0e3c4](../analysis/b0e3c4.json) | pass | pass | See numbered bus and rail groups. |
| C09 | [7adc1c](../analysis/7adc1c.json) | pass | pass | See numbered bus and rail groups. |
| C09 | [92a57e](../analysis/92a57e.json) | pass | pass | See numbered bus and rail groups. |
| C09 | [09e73e](../analysis/09e73e.json) | pass | pass | See numbered bus and rail groups. |
| C09 | [b7dc4d](../analysis/b7dc4d.json) | pass | pass | See numbered bus and rail groups. |
| C09 | [80ec79](../analysis/80ec79.json) | pass | pass | See numbered bus and rail groups. |
| C09 | [517830](../analysis/517830.json) | pass | pass | See numbered bus and rail groups. |
| C09 | [8be24d](../analysis/8be24d.json) | pass | pass | See numbered bus and rail groups. |
| C09 | [f4b591](../analysis/f4b591.json) | partial | partial | LSM6DS0 and LSM6DSO differ in final character. |
| C09 | [be9a0e](../analysis/be9a0e.json) | pass | pass | P1 and P2 are now classified as 110pF filter capacitors. |
| C09 | [b4b9cb](../analysis/b4b9cb.json) | pass | pass | See numbered bus and rail groups. |
| C09 | [d8e676](../analysis/d8e676.json) | pass | pass | See numbered bus and rail groups. |
| C10 | [91f4a3](../analysis/91f4a3.json) | pass | pass | See numbered bus and rail groups. |
| C10 | [7a2636](../analysis/7a2636.json) | pass | pass | See numbered bus and rail groups. |
| C10 | [3f2db9](../analysis/3f2db9.json) | partial | partial | Review U2 LM3880 and sequencing pins. |
| C10 | [f3dc3c](../analysis/f3dc3c.json) | pass | pass | See numbered bus and rail groups. |
| C10 | [99df0c](../analysis/99df0c.json) | pass | pass | See numbered bus and rail groups. |
| C10 | [381743](../analysis/381743.json) | partial | partial | U2 separates HOST and SNSR buses. U1 is only on SNSR. U$2 has a 5V node. |
| C10 | [52c2f2](../analysis/52c2f2.json) | pass | pass | See numbered bus and rail groups. |
| C10 | [2f360f](../analysis/2f360f.json) | pass | pass | See numbered bus and rail groups. |
| C10 | [c686ca](../analysis/c686ca.json) | partial | partial | Review U2 AP3012 and surrounding power network. |
| C10 | [1bcbd2](../analysis/1bcbd2.json) | pass | pass | See numbered bus and rail groups. |
| C10 | [f7782f](../analysis/f7782f.json) | fix | fix | Group R4 and R5 with I2C0. Their selectable feed is VDDIO via JP8. Preserve separate VDDA and VDDIO. |
| C10 | [dc98a9](../analysis/dc98a9.json) | pass | pass | See numbered bus and rail groups. |
| C10 | [dacd7d](../analysis/dacd7d.json) | pass | pass | See numbered bus and rail groups. |
| C10 | [686b91](../analysis/686b91.json) | pass | pass | See numbered bus and rail groups. |
| C10 | [513ab9](../analysis/513ab9.json) | pass | pass | See numbered bus and rail groups. |
| C10 | [65bfe5](../analysis/65bfe5.json) | partial | partial | U4/U5 switched by I2C_OUT_EN. Separate internal sensor bus. 13 U1 singleton copper nets disagree with NC, including three routed stubs. |
| C10 | [1b639e](../analysis/1b639e.json) | partial | partial | Resolve controller, optical receiver and drive stages. |
| C10 | [b1b4a6](../analysis/b1b4a6.json) | partial | partial | Resolve controller, optical receiver and drive stages. |
| C10 | [489b92](../analysis/489b92.json) | partial | partial | J10 pins 1 and 1-2 DTR share a converted net but have no PCB net. Keep unresolved. |
| C10 | [8babd4](../analysis/8babd4.json) | pass | pass | NMOS-DUAL bridges two bus domains. Review both jumper banks and rail options independently. |
| C11 | [c5614e](../analysis/c5614e.json) | pass | pass | NMOS-DUAL bridges two bus domains. Review both jumper banks and rail options independently. |
| C11 | [27af3f](../analysis/27af3f.json) | pass | pass | NMOS-DUAL bridges two bus domains. Review both jumper banks and rail options independently. |
| C11 | [a7b7f4](../analysis/a7b7f4.json) | pass | pass | NMOS-DUAL bridges two bus domains. Review both jumper banks and rail options independently. |
| C11 | [059356](../analysis/059356.json) | pass | pass | NMOS-DUAL bridges two bus domains. Review both jumper banks and rail options independently. |
| C11 | [c51041](../analysis/c51041.json) | pass | pass | See numbered bus and rail groups. |
| C11 | [eb536c](../analysis/eb536c.json) | pass | pass | See numbered bus and rail groups. |
| C11 | [579fca](../analysis/579fca.json) | pass | pass | See numbered bus and rail groups. |
| C11 | [35ee05](../analysis/35ee05.json) | partial | partial | JP3 selects R2 15mR shunt from IN+ to IN-. R8 10k spans IN+ and IN-. J3 01x06 has five pins. |
| C11 | [130274](../analysis/130274.json) | pass | pass | See numbered bus and rail groups. |
| C11 | [62133e](../analysis/62133e.json) | partial | partial | U1 VOUT feeds IC3. IC2 VH rail has R1 and R2 sense network. Sensor identity must remain distinct. PCB title GM-102B conflicts with schematic title and U1. |
| C11 | [14c3cb](../analysis/14c3cb.json) | pass | pass | U1 VOUT feeds IC3. IC2 VH rail has R1 and R2 sense network. Sensor identity must remain distinct. |
| C11 | [d94306](../analysis/d94306.json) | pass | pass | U1 VOUT feeds IC3. IC2 VH rail has R1 and R2 sense network. Sensor identity must remain distinct. |
| C11 | [059954](../analysis/059954.json) | pass | pass | See numbered bus and rail groups. |
| C11 | [bad6d2](../analysis/bad6d2.json) | pass | pass | U1 VOUT feeds IC3. IC2 VH rail has R1 and R2 sense network. Sensor identity must remain distinct. |
| C11 | [949362](../analysis/949362.json) | pass | pass | U1 VOUT feeds IC3. IC2 VH rail has R1 and R2 sense network. Sensor identity must remain distinct. |
| C11 | [5c6b54](../analysis/5c6b54.json) | partial | partial | U1 VOUT feeds IC3. IC2 VH rail has R1 and R2 sense network. Sensor identity must remain distinct. PCB title GM-102B conflicts with schematic title and U1. |
| C11 | [eea23a](../analysis/eea23a.json) | partial | partial | FPC2534 title and U1 FPC2354 conflict. Connected ST5-ST8 standoffs. |
| C11 | [deffe6](../analysis/deffe6.json) | partial | partial | U1 VOUT feeds IC3. IC2 VH rail has R1 and R2 sense network. Sensor identity must remain distinct. U1 GM-602 omits B suffix. |
| C11 | [37de09](../analysis/37de09.json) | pass | pass | U1 VOUT feeds IC3. IC2 VH rail has R1 and R2 sense network. Sensor identity must remain distinct. |
| C11 | [7024c6](../analysis/7024c6.json) | pass | pass | See numbered bus and rail groups. |
| C12 | [256672](../analysis/256672.json) | fix | fix | J1 ASCL/ASDA does not share J2/J4/J5 SCX/SDX. Split J1 from B1. Keep J3 and R1/R7 pull-ups on SCX/SDX. |
| C12 | [697fc3](../analysis/697fc3.json) | pass | pass | U1 VOUT feeds IC3. IC2 VH rail has R1 and R2 sense network. Sensor identity must remain distinct. |
