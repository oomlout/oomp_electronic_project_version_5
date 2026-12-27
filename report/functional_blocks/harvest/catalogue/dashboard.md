# Local catalogue harvest

[Progress by full ID](progress.csv) · [Events](events.jsonl) · [Frozen assignments](queue.csv)

[Functional blocks](../../../../navigation/functional_block/CATALOGUE.md) · [Board patterns](../../../../navigation/board_pattern/CATALOGUE.md) · [Headers by function](../../../../navigation/functional_block/connector/header/BY_FUNCTION.md) · [Contact sheets](contacts) · [Coverage](coverage) · [Reviews](reviews)

[Closing review](reviews/M.md) · [Open decisions](reconciliation/decisions.md) · [Ranked components](reconciliation/missing_components.csv) · [Design comparisons](reconciliation/design_comparisons.csv)

Run `.\.venv\Scripts\python.exe -m boards.functional_blocks.catalogue.working --resume` from the repository root.

This table counts the 1,873 assignments. The [full inventory](reconciliation/boards.csv) adds ten reviewed pilots.

| Wave | Queue | Staged | Complete | Non-electrical | Partial | Blocked | Pending / active |
|---|---:|---:|---:|---:|---:|---:|---:|
| B | 20 | 0 | 20 | 0 | 0 | 0 | 0 |
| C | 222 | 0 | 182 | 0 | 40 | 0 | 0 |
| D | 225 | 0 | 203 | 6 | 16 | 0 | 0 |
| E | 170 | 0 | 158 | 0 | 12 | 0 | 0 |
| F | 80 | 0 | 67 | 0 | 13 | 0 | 0 |
| G | 212 | 0 | 185 | 0 | 27 | 0 | 0 |
| H | 67 | 0 | 67 | 0 | 0 | 0 | 0 |
| I | 178 | 0 | 175 | 0 | 3 | 0 | 0 |
| J | 319 | 0 | 307 | 0 | 12 | 0 | 0 |
| K | 223 | 0 | 172 | 0 | 51 | 0 | 0 |
| L | 104 | 0 | 85 | 0 | 19 | 0 | 0 |
| R | 53 | 0 | 8 | 8 | 37 | 0 | 0 |

## Open evidence and build failures

- 11c933 · Device identity disagreement BME680 / BME280 | U1 BME280 value conflicts with BME680 symbol and title. Hold sensor identity.
- 31610c · SCD40 and SCD41 assembly variant unresolved | Independent review held this design
- a4c0ba · SCD40 and SCD41 assembly variant unresolved | Independent review held this design
- b8811a · Device identity disagreement T5403 / T5400 | unresolved role U1 | U1 T5400 differs from T5403 in title.
- 2bef46 · U3 marked MIC5219 3.3V on a 2.8V named rail. Verify assembly. | Independent review held this design
- 95a7a2 · Device identity disagreement DPS310 / BMP280_COMBO | DPS310 title conflicts with BMP280_COMBO on U1. Equal terminal groups cannot establish fitted device equivalence.
- 43f33f · Device identity disagreement ADXL375 / ADXL343 | U1 ADXL343 markings disagree with ADXL375 title. Hold sensor reuse with 69bc24. | R1.A serves the LED, B and C reach CS_3V with C tied at both ends, D pulls SDO low.
- a2f44d · Device identity disagreement AS7343 / AS7341 | X reference is the bus IC. Exclude it from generic contacts and reassess nearby capacitors. | X1 AS7343 value differs from AS7341 symbol. Pulls use 1.8V internally. LED1 reaches LDR. Keep illumination di
- b56a90 · Device identity disagreement ENS161 / ENS160 | X reference is the bus IC. Exclude it from generic contacts and reassess nearby capacitors. | X1 ENS161 value differs from ENS160 symbol. Check VCC, 1.8V and 3.3V individually.
- bc601f · U$21 compound source name MPU-9250_ICM20948. Q2/R2 span INT and SDO/ADR on two domains.
- 17f708 · LIS331 title and LIS3DHTR symbol disagree | Independent review held this design
- 674634 · LSM6DSOW value, LSM6DS3 symbol.
- 6609c1 · JP2 exposes the translated bus on pins 8 and 10. Sensor absent from schematic as standalone IC. IC1 5.0V and flying capacitor. | unresolved role IC1
- d63727 · QMC5883P value, MMC5883MA symbol.
- 87b53c · SGP40 value uses SGP30 symbol.
- 72b0b1 · SGP41 value uses SGP30 symbol.
- fa909c · Device identity disagreement SPA06-003 / BMP280 | U1 value SPA06-003 uses BMP280_COMBO library symbol.
- 59069a · TCS3430 title differs from TCS34303 value.
- 8cf001 · LED1 LDR to VCC. X1 value TCS3448 uses AS7341 symbol.
- dbf220 · Device identity disagreement Project variant / VL53L0X symbol | VL53L0X value and symbol conflict with project title. Avoid device reuse by title.
- 23ceca · Device identity disagreement Project variant / VL53L0X symbol | VL53L0X value and symbol conflict with project title. Avoid device reuse by title.
- 98841a · Device identity disagreement Project variant / VL53L0X symbol | VL53L0X value and symbol conflict with project title. Avoid device reuse by title.
- 188ece · Device identity disagreement Project variant / VL53L0X symbol | U1 VL53L0X project variant held by identity rule. Verify part identity before reuse.
- 8bb123 · VL53L5CX title and VL53LC5 value conflict.
- 406e63 · VL53L7CX value, VL53LC5 symbol.
- cc8a6e · L3GD20 value uses GYRO_L3G2400D symbol.
- dc82e3 · L3GD20 value uses GYRO_L3G2400D symbol.
- f4dc2d · AK9753 value uses AK9750 symbol.
- f4b591 · LSM6DS0 and LSM6DSO differ in final character.
- 3f2db9 · Review U2 LM3880 and sequencing pins. | unresolved role U2
- 381743 · U2 separates HOST and SNSR buses. U1 is only on SNSR. U$2 has a 5V node. | unresolved role U2 | unresolved role U$2
- c686ca · Review U2 AP3012 and surrounding power network. | unresolved role U2
- 65bfe5 · unexpected copper U1.31 | unexpected copper U1.32 | unexpected copper U1.1 | unexpected copper U1.14 | unexpected copper U1.15 | unexpected copper U1.16 | unexpected copper U1.2 | unexpected copper U1.3 | unexpected copper U1.4 | unexpected copper U1
- 1b639e · Resolve controller, optical receiver and drive stages. | unresolved role U5 | unresolved role U3 | unresolved role U4 | unresolved role U1 | unresolved role U6
- b1b4a6 · Resolve controller, optical receiver and drive stages. | unresolved role U3 | unresolved role U4 | unresolved role U1 | unresolved role U5
- 35ee05 · JP3 selects R2 15mR shunt from IN+ to IN-. R8 10k spans IN+ and IN-. J3 01x06 has five pins.
- 62133e · U1 VOUT feeds IC3. IC2 VH rail has R1 and R2 sense network. Sensor identity must remain distinct. PCB title GM-102B conflicts with schematic title and U1.
- 5c6b54 · U1 VOUT feeds IC3. IC2 VH rail has R1 and R2 sense network. Sensor identity must remain distinct. PCB title GM-102B conflicts with schematic title and U1.
- eea23a · FPC2534 title and FPC2354 value disagree | unresolved role U1 | unresolved role ST5 | unresolved role ST6 | unresolved role ST7 | unresolved role ST8 | Independent review held this design
- deffe6 · U1 VOUT feeds IC3. IC2 VH rail has R1 and R2 sense network. Sensor identity must remain distinct. U1 GM-602 omits B suffix.
- 60bece · U1 HC versus LVC inverter | U1 is marked 74HC1G04 with a 74LVC1G04 symbol. Verify the fitted logic family.
- 805be8 · D3 Schottky symbol versus 1N400x value | Resolve Schottky symbol and 1N400x/SM4002 value for D3.
- 49c7e7 · LED1 3535 versus 2020 LED package | LED1 SK6812-3535 conflicts with the SK6812_2020 footprint. Verify the package.
- 204662 · O1 TSMP96000 versus TSMP9600TT receiver | Verify O1 variant against the conflicting receiver markings.
- 287d72 · U1 FRAM title versus generic flash symbols | U2 FRAM title versus generic flash symbols | SPI FRAM title and board lettering conflict with two generic SPI Flash values. Verify technology and population.
- 2db3b8 · U1 HIH6130 versus HIH6131 sensor | Resolve HIH-6130 board marking and HIH6131 schematic value.
- ef78d0 · U1 3.3 V title, NCP1402 output suffix unspecified | Board says 3.3V OUT. U1 NCP1402 value uses NCP1400 symbol without variant suffix. L1, D1.A and LX meet. Hold output variant separately from d80f43.
- d80f43 · U1 5 V title, NCP1402 output suffix unspecified | Board says 5V OUT. U1 NCP1402 value uses NCP1400 symbol without variant suffix. EN and OUT share VOUT. Hold output variant separately from ef78d0.
- 1d883e · U1 74HC595 title versus 74LS595D
- 65a686 · SW1 CHOC title versus MX socket
- 5f36bb · IC1 AP6302 title versus AP3602 IC
- 2df3b9 · Unassigned ALPHABET pad field | unresolved role U$1 | unresolved role U$10 | unresolved role U$100 | unresolved role U$11 | unresolved role U$12 | unresolved role U$13 | unresolved role U$14 | unresolved role U$15 | unresolved role U$16 | unresolved 
- e05a59 · R1 33K symbol versus 33 value
- df9be8 · Ground structure needs antenna review
- f5fe5b · Via array without schematic pin assignments
- fa7c6e · Via array without schematic pin assignments
- 542366 · Resolve R4 termination value 220 against the 22OHM symbol.
- 46bc39 · Verify PIC18F2553 project identity against the PIC18F2455 value and symbol at U2.
- acfa90 · Verify U2 marked FTS31XS-U against the FT231XS symbol.
- d4e9a3 · Verify SW1 value EG1319 against the EG1390 footprint and U1 MBT40 against the MDBT40 package.
- 2f6968 · Confirm target identity and fixture connections. Schematic mentions NEO-M8P but PCB text says Spectral Triad SEN-15050.
- f4dbc1 · Check C1. Its 10uF value and 3.3V bypass placement conflict with the resistor symbol.
- 3b9910 · CP2102N title versus CP2104 symbol and CP210x value on U3. Verify fitted device.
- dc5b34 · Twelve routed groups without schematic terminals. Reconstruct prototype strips before reuse.
- 411239 · IC1 value TJA1051T/3 conflicts with TCAN1051V symbol. Check assembly record.
- 3bc986 · IC1 value CH9102F conflicts with CP2102N-24 symbol and CP2014VREG label.
- e73d07 · U3 LM117 value conflicts with LM1117 symbol. Verify regulator variant and unassigned OUT pad 4.
- 868e97 · U1 value CAT24C51 conflicts with RM24C512C symbol. Verify memory device.
- 06100a · Verify the MAX17048 device mapping. X3 SDA and SCL labels oppose the connector functions in both original files.
- 92f702 · Verify L1 marked SDER041H-2R2MS against the NRH2412T package before reuse.
- a88429 · Verify Q1 MMUN2133LT1G against MUN2114T1 and R3 marked 1.87M against the 1.85M note.
- a03977 · Verify R4 and R7 marked 750K and 1.125M against 750OHM symbols and the 1.125k schematic note.
- 92a7c4 · Check 12.5mm board legend against 24.5mm title and BATTCON_245MM_PTH package.
- 2ed476 · Verify IC1 74VHCT125PW versus ABT technology and Q1 DTC143ZUAT106 versus MUN2211T1 before reuse.
- 95be97 · Reconstruct PR1 through PR23, each with two wires and three vias but no schematic contacts. Three additional single vias are separate.
- 9ee84d · Verify T1 marked MMUN2133LT1G against Eagle technology MUN2114T1 and check R3 against sheet notes.
- c4fbf5 · Verify T1 marked MMUN2133LT1G against Eagle technology MUN2114T1 and check R3 against sheet notes.
- ab4e62 · Verify Q1 marked MMUN2133LT1G against Eagle technology MUN2114T1 and check R3 against sheet notes.
- e3d0a2 · Check L1 and L2 YSMC0420V-4R7M against the NR401 land pattern before reuse.
- 35dcd4 · Verify L1 marked NRS5030T1R0NMGJ against TDK_VLC5045 before reuse.
- 9b8a20 · Verify IC1 TLV62569 versus AP3429/A and L1 252012CDMCDDS-2R2MC versus NRH2412T.
- 7fafdc · Binary Eagle source. Exported schematic and copper only, original terminal groups unverified. | Converted edge is a fragment outside the electrical pads. | Binary originals cannot be independently reconciled with XML reader
- b41db7 · Original layer 20 spans x 0 to 160 mm. RV1 to RV5 lie outside at negative x. Verify intended placement before reuse. | All five potentiometers lie beyond the original Eagle dimension rectangle.
- a16cb4 · Original layer 20 spans x 0 to 160 mm. RV1 to RV5 lie outside at negative x. The Teensy placeholder is also outside. Verify intended placement before reuse. | All five potentiometers lie beyond the original Eagle dimension rectangle.
- b8852d · Check reversed X1 symbol functions against USB-A-H physical pad orientation before reuse.
- ae0438 · Verify IC2 AT90USB162 against the ATMEGA32U2 device mapping.
- b2ad74 · Verify IC4 APX803-SAG value against the AXP083-SAG reset supervisor symbol.
- 35afdc · Check IC4 CH9102F against CP2102N-24, Q5 dual NPN against dual MOSFET and IC1 AHCT against AHC before reuse.
- f501be · Verify IC1 74HCT1G125 against the AHC device before relying on logic compatibility.
- 4f26bd · Verify IC1 74HCT1G125 against the AHC device before relying on logic compatibility.
- 1f2a53 · Verify IC1 74HCT1G125 against the AHC device before relying on logic compatibility. The DBV value also differs from the DCK SC70-5 footprint.
- e5aa26 · Verify IC1 74HCT1G125 against the AHC device before relying on logic compatibility.
- 400ede · Verify IC2 74HCT2G34 against the 74LVC2G34 symbol before relying on logic compatibility.
- 4edbf9 · Q5 value specifies dual NPN but the device and gate pins specify dual N-channel MOSFET. Verify the boot circuit.
- 7ed2bc · Check IC5 AXP803 value against AXP083 symbol and Q5 IRLML0100 against IRLML2060 before reuse.
- bf542b · missing pad -0.1 | split or absent net GND at -0.1 | terminal difference GND [('-0', '1'), ('HYPHEN0', '1')] | Binary Eagle source. Exported schematic and copper only, original terminal groups unverified. | PCB electrical contacts without schematic m
- e11881 · Check Q5 IRLML0100 value against IRLML2060 symbol before reuse.
- e43d58 · Verify IC2 74HCT1G125 against AHC symbol before relying on logic compatibility.
- a8a860 · Review the 107 copper-only groups in the prototype area before whole-board reuse.
- 99532e · missing pad -0.1 | split or absent net GND at -0.1 | terminal difference GND [('-0', '1'), ('HYPHEN0', '1')] | Binary Eagle source. Exported schematic and copper only, original terminal groups unverified. | PCB electrical contacts without schematic m
- bda88a · Confirm IC1 NCP1402 value against NCP1400 library device before reuse.
- 67fd51 · A1 value says 3.2 by 1.6 mm while the source footprint is 8 by 1 mm. Confirm antenna fit.
- 6b229a · U2 SPX3819M5-L-5-0 value differs from the MIC5219 symbol. Confirm variant.
- cdf6ac · Check FTS31XS-U value against FT231XS library device.
- 6a95c0 · Q5 value specifies dual NPN but device and gate pins specify dual N-channel MOSFET. Verify fitted technology.
- f05299 · CN1 MiniB value differs from the Micro USB 20329 symbol and package. Verify the connector.
- ca26dd · Binary Eagle source. Exported schematic and copper only, original terminal groups unverified. | Binary Eagle. Recheck the original schematic and board terminal groups. | Binary originals cannot be independently reconciled with XML reader
- caf987 · missing pad J1.5 | split or absent net GND at J1.5 | terminal difference GND [('J1', '5')] | J1 pin 5 is grounded in the schematic but has no numbered board pad. Verify the USB footprint. | board_to_export
- 936b9e · Binary Eagle source. Exported schematic and copper only, original terminal groups unverified. | Binary Eagle pair prevents independent verification of original signal and gate assignments. Recover XML or an independent native export. | Binary origina
- fc42ea · Original Eagle board has 67 layer 19 airwires and 40 multiple-contact groups but no traces, vias or zones. Recover routed fixture CAD and verify switch and probe connections. | Multiple contacts share a net without routed tracks or vias. Review coppe
- 3b031c · Original PCB has zones but no routed segments or vias. U1.11–13 are unassigned despite separate RESET and D/C networks. Recover routed CAD and verify the intended panel connections. | Multiple contacts share a net without routed tracks or vias. Revie
- 252661 · Binary Eagle source. Exported schematic and copper only, original terminal groups unverified. | Binary originals cannot be independently reconciled with XML reader
- 7380fd · Trust M project versus OPTIGA_TRUST_X device. Verify fitted variant against the source BOM and exact device pinout.
- 127d1a · MSA311 project versus MSA301 device. Verify fitted variant against the source BOM and exact device pinout.
- 7658cb · Binary Eagle source. Exported schematic and copper only, original terminal groups unverified. | Binary originals cannot be independently reconciled with XML reader
- 5e1955 · ADS1115 project versus ADS1015IDGST device. Verify fitted variant against the source BOM and exact device pinout.
- 5b44ab · PCB legend and project identify OV5640 but X1 uses CAMERA_OV2640 and OV2640FSL. Confirm module and connector pinout against the intended variant.
- f142cf · The original display device says 1.28IN while its footprint says 2.83IN and the board legend says 2.8 inches. Verify module and connector fit.
- 2f7a11 · Binary Eagle source. Exported schematic and copper only, original terminal groups unverified. | Binary originals cannot be independently reconciled with XML reader
- 07361c · Binary Eagle source. Exported schematic and copper only, original terminal groups unverified. | Binary originals cannot be independently reconciled with XML reader
- 7bcdbe · The PCB legend and title identify ISM330DHCX. U$35 is LSM6DSOX with no value override. Confirm the fitted IMU and pinout.
- 9b7230 · Binary Eagle source. Exported schematic and copper only, original terminal groups unverified. | Binary originals cannot be independently reconciled with XML reader
- 92bf95 · split or absent net Net-(JP2-Pad8) at JP4.8 | split or absent net Net-(JP2-Pad8) at U$1.D7 | terminal difference Net-(JP2-Pad8) [('JP4', '8'), ('U$1', 'D7')] | unmapped nets ['N$101'] | Binary Eagle source. Exported schematic and copper only, origina
- 95f0d6 · U3 specifies TS2012 on an AUDIOAMP_TPA2012D2 symbol. Confirm the fitted WQFN20 variant and pinout.
- 307847 · U4 specifies TS2012 on an AUDIOAMP_TPA2012D2 symbol. Confirm the fitted WQFN20 variant and pinout.
- 4bbca2 · Confirm flash capacity and fitted device for U3. The 4MB value and AT25SF041 symbol are ambiguous.
- ffd8c6 · Confirm the fitted codec and pinout. Project VS1033D, U2 value VS1053, symbol VS1033.
- 22d015 · Confirm the fitted codec and pinout. Project VS1063, U2 value VS1053, symbol VS1033.
- ae0c58 · Confirm U1 SIM800H versus SIM800L before selecting the assembled module.
- 295755 · Check the SOT23 reset device. IC4 is marked APX803-SAG on an AXP083-SAG symbol.
- cef1e7 · Verify ESP32-S3-MINI-1-N4R2 fit against the ESP32-S2-MINI-1 footprint.
- 5838b1 · Confirm the SOT23 reset part. IC5 value AXP803 differs from AXP083-SAG.
- d9150f · Confirm the SOT23 reset part. IC5 value AXP803 differs from AXP083-SAG.
- 4f78bc · Confirm the 40-way X3 connector. Value XF2-40-RARBT uses footprint 4-1734839-0.
- 276bef · Confirm SK6812 versus WS2812B for all 64 pixels.
- a893dc · Confirm IC2 microphone fit. ICS-43434 uses the SPH0645LM4H footprint.
- 5aeb51 · Binary Eagle source. Exported schematic and copper only, original terminal groups unverified. | Binary originals cannot be independently reconciled with XML reader
- 6c20dd · Check SP1 fit. Its 8MM value uses BUZZER_SMT_5MM lands.
- 3b32ea · BME280 and BME680 share VSENSOR and I²C. Check which is fitted.
- 9b9739 · Check assembly for S3 module on S2 footprint, AP2112 or RT9080 regulator.
- 3e8138 · BME280 and BME680 share VSENSOR and I²C. Check which is fitted. Verify the S3 module on S2 lands.
- 11d49f · Check assembly for S3 module on S2 footprint, AP2112 or RT9080 regulator.
- 8b2f51 · Confirm SIM800H versus SIM800L and the X7 part used on the FM antenna path.
- f454df · Check assembly for C6 module on PICO footprint, AP2112 or RT9080 regulator.
- afcd33 · Check assembly for AP2112 or RT9080 regulator.
- a2d62c · Check assembly for AP2112 or RT9080 regulator.
- 167c64 · Confirm the W25Q64JVSSIQ flash package on USON8_4X4 and the RT9080/AP2112 choice.
- f46aa4 · Verify controller population. The RP2350 symbol has a DNP value on X2.
- 44a5cf · Confirm the exact controller. The project names RT1011 while IC2 is IMX_RT1010.
- 27263e · Binary Eagle source. Exported schematic and copper only, original terminal groups unverified. | Binary originals cannot be independently reconciled with XML reader
- c3db2e · split or absent net Net-(BATT0-+1) at BATT0.+2 | unexpected copper BATT0.+1 | missing pad C1.1 | split or absent net +9V at C1.1 | missing pad C1.2 | split or absent net GND at C1.2 | missing pad C2.+ | split or absent net +9V at C2.+ | missing pad C
- 31474c · split or absent net GND at BAT0.- | split or absent net Net-(BAT0-+1) at BAT0.+2 | unexpected copper BAT0.+1 | split or absent net +9V at C1.1 | missing pad C2.+ | split or absent net +9V at C2.+ | missing pad C2.- | split or absent net GND at C2.- |
- c48b8c · Confirm U4. The FTS31XS-U value conflicts with the FT231XS symbol on SSOP20 lands.
- f32cdc · Confirm U4. The FTS31XS-U value conflicts with the FT231XS symbol on SSOP20 lands.
- 68b822 · U2 MIC5323-3.3 value overrides MIC5205 device. Confirm the regulator and BP pin.
- 8e789c · Verify D2 to D9 diode type and variant. The Schottky library device disagrees with 1N4148 values.
- 129b85 · U3 FAN5333BSX on FAN5331 device requires confirmation before relying on the backlight circuit.
- 1823f8 · Confirm light sensor U4. ALS-PT21 value and PT26-21C package disagree.
- 95d659 · Binary Eagle source. Exported schematic and copper only, original terminal groups unverified. | D2 lands outside the board. Original Eagle terminal groups require a readable source. | Binary originals cannot be independently reconciled with XML reade
- c66d18 · Confirm J4 antenna connector. Its U.FL value conflicts with the SMA edge package.
- da55cc · Confirm U4 band. E19-915M30S value contradicts 433 MHz title and device.
- 81c270 · Confirm U4 band. E19-915M30S value contradicts 868 MHz title and device.
- b0b20e · Confirm U1 sensor. DPS3 value on a BMP280_COMBO device is insufficient to identify the fitted part.
- 4d8396 · Confirm light sensor U4. ALS-PT21 value and PT26-21C package disagree.
- a7e35e · Confirm both buffer variants. The 74AHCT245 value conflicts with 74LCX245 symbols in the +5V path. Confirm U2 AP2112K versus LP2985.
- 0bf51b · Confirm both buffer variants. The 74AHCT245 value conflicts with 74LCX245 symbols in the +5V path. Confirm U2 AP2112K versus LP2985.
- 8dc4e5 · Confirm light sensor U4. ALS-PT21 value and PT26-21C package disagree.
- 6e8748 · Confirm AD7680 versus AD7940 at U106 before interpreting serial results.
- a8b1af · Confirm IC1 VHCT versus ABT logic family. Verify SIM800H/L module choice.
- 10b229 · Confirm IC1 VHCT versus ABT logic family.
- 3449bf · U$1 MR210PB value conflicts with the MR210PA device and package. Confirm module.
- 1a3356 · missing pad C25.1 | split or absent net GND at C25.1 | missing pad C25.2 | split or absent net VCC at C25.2 | missing pad C26.1 | split or absent net GND at C26.1 | missing pad C26.2 | split or absent net VCC at C26.2 | missing pad C27.1 | split or a
- 72705e · Confirm SW1 and SW2 fit. Both have IT-1109S values on IT-1102W footprints.
- ea755f · Binary Eagle source. Exported schematic and copper only, original terminal groups unverified. | Binary originals cannot be independently reconciled with XML reader
- 16958c · IC1 selects AHC technology but both CAD values say 74HCT1G125DBV. Verify fitted logic family before reuse.
- ff5855 · Confirm U2 identity. FT231X-S deviceset and FTS31XS-U value and technology disagree in the source.
- d5a61f · Confirm ATMEGA328 value versus ATMEGA168 device at U1 and the breakaway outline.
- 6d7cd2 · Confirm light sensor U4. ALS-PT21 value conflicts with PT26-21C package.
- 510205 · Confirm U4 LPC213X versus LPC 2148 legend. R18 to R20 are beyond the 60.96 mm outline.
- 85914d · Confirm U3 population. The source lists ATSAMS70N19A-AN and ATSAMS70N20A-AN for different voice counts.
- 726526 · Confirm IC1 drive family. The 74HCT1G125DBV value conflicts with the AHC device.
- 01de2e · Confirm L-band assembly. The non-L-band note omits U14 and requires BYPASS1 and BYPASS2 closed.
- d0f9d9 · Confirm U8 population. The NEO option requires USB2513 or higher per the drawing.
- 1eab69 · Confirm U2 AP2112K versus LP2985, D3 1N4148 versus Schottky, and U9 ESP32-C6-MINI fit on ESP32-PICO-MINI lands.
- b20408 · Confirm U4 ALS-PT21 versus PT26-21C footprint.
- 9c8c5a · Confirm U4 ALS-PT21 versus PT26-21C footprint.
- 48d350 · Confirm U4 ALS-PT21 versus PT26-21C footprint. Confirm U3 FAN5333BSX versus FAN5331 symbol.
- 1ea811 · Confirm D4 to D6. BA340A values conflict with the B340A device designation.
- f9d0af · Confirm GPS population. D2523T U6 and EM406 U9 share GPS_RX and GPS_TX but use different supplies and pad assignments.
- c32ede · Confirm U2 ALS-PT21 versus PT26-21C footprint.
- 8bab97 · Confirm IC4 reset supervisor. APX803-SAG value differs from AXP083-SAG device.
- a452a8 · Confirm U402 logic family, U403 adjustable regulator, LMV321 versus LMV331, shift logic and SI2301 parts before assembly.
- ac0d97 · Confirm U402 logic family, U403 adjustable regulator, LMV321 versus LMV331, shift logic and SI2301 parts before assembly.
- ca8884 · missing schematic export
- 308c4f · missing schematic export
- b5f219 · missing schematic export
- 4512f5 · missing schematic export
- 365ef9 · missing schematic export
- 7ca623 · missing schematic export
- ce97f9 · missing schematic export | repeated BOM reference >NAME | repeated BOM reference >NAME | unassigned BOM ['>NAME']
- b77063 · missing schematic export
- 033b43 · missing schematic export
- b7ed25 · missing schematic export
- 14e497 · missing schematic export
- 3d80c3 · missing schematic export
- e74f67 · missing schematic export
- cf7833 · missing schematic export
- 25918a · missing schematic export
- f75619 · missing schematic export
- 697b7d · missing schematic export
- 579af2 · missing schematic export
- 88761c · missing schematic export
- 0e8ea7 · missing schematic export
- d4caf4 · missing schematic export
- 2b4819 · missing schematic export
- e556e4 · missing schematic export
- 164d24 · missing schematic export
- f3ceae · missing schematic export
- 0cdb2d · missing schematic export
- 845569 · missing schematic export
- b3d9ec · missing schematic export
- 0d6455 · missing schematic export
- 03505a · missing schematic export
- 26a310 · missing schematic export
- db9253 · missing schematic export
- 80114c · missing schematic export | Legacy GND and /RESET terminal disagreement at J20 and S1
- b3c4cc · missing board outline | missing schematic export
- b6ddc3 · missing board outline | missing schematic export
- eee778 · missing board outline
- 12377b · missing board outline
