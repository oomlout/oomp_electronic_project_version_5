# Independent electrical review of K01 through K22

All reviewed corrections have been integrated and checked against the staged partition hashes.

Of 110 projects, 79 passed the partition and scoped reuse checks. 31 remain partial. These checks address CAD evidence. Assembly, ratings, isolation, jumper cut states, electrical continuity and operation remain unverified.

| Batch | Boards | Partial | Terminals | Occupied leaves | Blocks | Physical rows | Cached pads | Check seconds |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| [K01](K01-electrical.json) | 5 | 2 | 2288 | 416 | 299 | 140 | 2322 | 20.25 |
| [K02](K02-electrical.json) | 5 | 3 | 935 | 257 | 171 | 18 | 978 | 12.80 |
| [K03](K03-electrical.json) | 5 | 1 | 1497 | 413 | 332 | 33 | 1540 | 25.98 |
| [K04](K04-electrical.json) | 5 | 4 | 1327 | 264 | 170 | 16 | 1379 | 27.83 |
| [K05](K05-electrical.json) | 5 | 1 | 2025 | 375 | 271 | 16 | 2075 | 30.44 |
| [K06](K06-electrical.json) | 5 | 0 | 1325 | 384 | 275 | 8 | 1458 | 24.71 |
| [K07](K07-electrical.json) | 5 | 0 | 2053 | 533 | 386 | 9 | 2087 | 19.73 |
| [K08](K08-electrical.json) | 5 | 3 | 1402 | 407 | 253 | 13 | 1427 | 22.00 |
| [K09](K09-electrical.json) | 5 | 3 | 1208 | 291 | 212 | 6 | 1258 | 26.02 |
| [K10](K10-electrical.json) | 5 | 5 | 1200 | 229 | 179 | 12 | 1264 | 23.93 |
| [K11](K11-electrical.json) | 5 | 2 | 1190 | 278 | 218 | 13 | 1241 | 29.01 |
| [K12](K12-electrical.json) | 5 | 0 | 1310 | 321 | 254 | 15 | 1370 | 36.81 |
| [K13](K13-electrical.json) | 5 | 1 | 1314 | 302 | 244 | 20 | 1369 | 34.97 |
| [K14](K14-electrical.json) | 5 | 1 | 1490 | 381 | 329 | 35 | 1548 | 42.46 |
| [K15](K15-electrical.json) | 5 | 0 | 1100 | 271 | 246 | 15 | 1147 | 20.53 |
| [K16](K16-electrical.json) | 5 | 1 | 1156 | 286 | 243 | 17 | 1204 | 27.24 |
| [K17](K17-electrical.json) | 5 | 2 | 1120 | 266 | 230 | 28 | 1134 | 25.09 |
| [K18](K18-electrical.json) | 5 | 0 | 1139 | 251 | 217 | 25 | 1198 | 33.45 |
| [K19](K19-electrical.json) | 5 | 2 | 964 | 197 | 165 | 8 | 1000 | 20.98 |
| [K20](K20-electrical.json) | 5 | 0 | 1064 | 170 | 114 | 2 | 1098 | 18.17 |
| [K21](K21-electrical.json) | 5 | 0 | 1373 | 328 | 275 | 33 | 1438 | 48.57 |
| [K22](K22-electrical.json) | 5 | 0 | 1225 | 296 | 234 | 31 | 1291 | 28.79 |
| Total | 110 | 31 | 29705 | 6916 | 5317 | 513 | 30826 | 599.77 |

## Source checks and exceptions

- Rechecked 2321 source and normalized file entries. For 106 XML pairs I compared gates, package connects, pin references, pad numbers, signal contacts and corresponding exported groups. I counted 287 repeated signal contacts separately from unique pads. 27 implicit records have scoped evidence in the receipts.
- For 26 corrected exports I compared 2076 updated pin records with the complete original groups, including singletons. The exports stay unchanged. The affected projects are fbdae9, 307847, 4bbca2, f1cf7e, cef1e7, 4f78bc, 5e9daf, 84953d, fb127e, a8c1f3, aa1677, baccbe, 581097, 276bef, 8b2f51, 4cf6f1, aa550e, e175ef, 16a614, c6839c, 0fbcce, a476ca, 27c9b5, 28b546, 738ab1, a8012a.
- Four binary Eagle pairs lack independent raw terminal recovery. The converted groups match the exported groups on 27263e and 5aeb51. On 5aeb51, U$1, U$2 and U$6 are isolated 1 mm fiducials. On c3db2e, 65 exported groups and 25 converted copper groups differ, with DIS1.6 preserved as a PCB-only terminal. On 31474c the corresponding counts are 38 and 32. The clock connector descriptions refer to the exported schematic only.
- Of 30826 cached pad centres, 57 connector contacts or supports intersect slotted or open geometry and 56 are edge contacts on four QT Py designs. Each of the eight rows has seven through holes and seven matching edge contacts. Open panel strokes on fbdae9, 42ad79, c3db2e and 31474c restrict outline conclusions. The receipts retain duplicate MicroMod edge strokes and the extra side strokes on fa03be and 7eda92. Board dimensions describe the saved drawing, including any panel.
- 42ad79 alone has zero track segments. Its 125 open ten-contact rows have 1,250 pad centres with no assigned copper, vias or traces. No common row connections are assumed.
- The route checks covered 78162 segments, 12128 vias and 63869 zone records. The 242 jumper records include available pad layers, trace endpoints and package strokes. 18 individual segments have opposite ends within different pad extents on matching layers. These include named and contactless strokes. Logical nets stay separate even when copper extents overlap.
- Direct endpoint observations were f1cf7e SJ1 (GND), f1cf7e SJ2 (3.3V_A), f1cf7e SJ3 (3.3V), 41bc90 SJ4 (3.3V), 5aeb51 SJ1 (GND), 5aeb51 SJ2 (N$6), 040a10 SJ1 (N$17), 040a10 SJ2 (N$18), 9d26c0 SJ2 (N$1), 9d26c0 SJ5 (N$6), 9d26c0 SJ6 (N$9), 9d26c0 SJ8 (N$11), 9d26c0 SJ9 (N$10), 3a104c RESET-EN0 (RESET), 3a104c VSELECT0 (N$8), 472399 RESET-EN0 (RESET), 472399 VSELECT0 (N$8), 738ab1 JP17 (N$4).
- Of 5317 blocks, 2576 were distinct in the comparison scope, 1243 matched an earlier registry entry, 177 matched another block in the same review run and 1321 came from partial projects. Each comparison used component identity, terminal units, circuit shape, shared boundaries and the far ends of anonymous ports. Scope counts depend on the review run and frozen registry snapshot in each receipt.

## Part and interface decisions

- 70 unsupported matches were retained as candidates. The 3.5 mm J1 terminal on fbdae9 differs from a 2.54 mm row. The 1X01_2MM pads on 02a790 and 7a1676 do not establish a 2.54 mm pitch. FB2 on fa03be specifies 470 ohms at 100 MHz and 1 A, conflicting with a 600 ohm 500 mA match. On c48b8c, SJ4 selects the RF path to J1 and uses jumper lands. On 276bef, each of the 64 pixel values is WS2812B despite the SK6812 project name.
- IC1 identifies ATmega32U4 on 5aeb51 with TQFP44 and on 6c20dd and 8b2f51 with TQFN44_7MM. D+, D−, VBUS and UCAP corroborate the USB role. UVCC is open on the two MU exports. On 1832cb, U1 identifies ATmega128RFA1 on QFN-64 with RFP and RFN via C16 and C17 marked JUMP. Its six FTDI_BASIC lands on JP9 have 2.54 mm pitch. RX0 and TX0 reach U1, C15 couples DTR to reset and CTS is open. JP7 shares J3, JP6 and JP8 upstream of S2.
- On 16a614, c6839c and 0fbcce, JP2 is CONN-11443 on JST-2-SMD with 2 mm between the battery and return pads. The two additional NC pads are supports. U2 on c6839c uses ESP-WROOM-32-NARROW and U5 on 0fbcce uses ESP-WROOM-32EU-NARROW. Each module exposes ADC, I²C, SPI and serial signals plus CHIP_PU. On c48b8c and f32cdc, JP4 is a 2 mm JST and JP6 a 3.5 mm screw terminal sharing VIN and ground with JP5.
- X1 on bb6a49, 6a76ad and 3a8b43 uses ANT_2450AT18B100. A zero-ohm L2 reaches the radio input. C9 is TBD. On 449dd6, the controller and coil drivers share ground. U2 accepts controls 1 and 2 and reaches OPTO_3 and OPTO_4. U3 accepts controls 3 and 4 and reaches OPTO_1 and OPTO_2.
- Test contact rows TP1 to TP3 on f1cf7e have typed descriptions. ISP test arrays on ea41bb and 449dd6 are excluded. MicroMod card edges stay separate from physical headers. Every reviewed header assignment includes all connected peer pins.

## Partial decisions

| Project | Outstanding check |
|---|---|
| 95f0d6 | U3 specifies TS2012 on an AUDIOAMP_TPA2012D2 symbol. Confirm the fitted WQFN20 variant and pinout. |
| 307847 | U4 specifies TS2012 on an AUDIOAMP_TPA2012D2 symbol. Confirm the fitted WQFN20 variant and pinout. |
| 4bbca2 | Confirm flash capacity and fitted device for U3. The 4MB value and AT25SF041 symbol are ambiguous. |
| ffd8c6 | Confirm the fitted codec and pinout. Project VS1033D, U2 value VS1053, symbol VS1033. |
| 22d015 | Confirm the fitted codec and pinout. Project VS1063, U2 value VS1053, symbol VS1033. |
| ae0c58 | Confirm U1 SIM800H versus SIM800L before selecting the assembled module. |
| 295755 | Check the SOT23 reset device. IC4 is marked APX803-SAG on an AXP083-SAG symbol. |
| cef1e7 | Verify ESP32-S3-MINI-1-N4R2 fit against the ESP32-S2-MINI-1 footprint. |
| 5838b1 | Confirm the SOT23 reset part. IC5 value AXP803 differs from AXP083-SAG. |
| d9150f | Confirm the SOT23 reset part. IC5 value AXP803 differs from AXP083-SAG. |
| 4f78bc | Confirm the 40-way X3 connector. Value XF2-40-RARBT uses footprint 4-1734839-0. |
| 276bef | Confirm SK6812 versus WS2812B for all 64 pixels. |
| a893dc | Confirm IC2 microphone fit. ICS-43434 uses the SPH0645LM4H footprint. |
| 5aeb51 | Binary Eagle source. Exported schematic and copper only, original terminal groups unverified. |
| 6c20dd | Check SP1 fit. Its 8MM value uses BUZZER_SMT_5MM lands. |
| 3b32ea | BME280 and BME680 share VSENSOR and I²C. Check which is fitted. |
| 9b9739 | Check assembly for S3 module on S2 footprint, AP2112 or RT9080 regulator. |
| 3e8138 | BME280 and BME680 share VSENSOR and I²C. Check which is fitted. Verify the S3 module on S2 lands. |
| 11d49f | Check assembly for S3 module on S2 footprint, AP2112 or RT9080 regulator. |
| 8b2f51 | Confirm SIM800H versus SIM800L and the X7 part used on the FM antenna path. |
| f454df | Check assembly for C6 module on PICO footprint, AP2112 or RT9080 regulator. |
| afcd33 | Check assembly for AP2112 or RT9080 regulator. |
| a2d62c | Check assembly for AP2112 or RT9080 regulator. |
| 167c64 | Confirm the W25Q64JVSSIQ flash package on USON8_4X4 and the RT9080/AP2112 choice. |
| f46aa4 | Verify controller population. The RP2350 symbol has a DNP value on X2. |
| 44a5cf | Confirm the exact controller. The project names RT1011 while IC2 is IMX_RT1010. |
| 27263e | Binary Eagle source. Exported schematic and copper only, original terminal groups unverified. |
| c3db2e | Restore a matching editable source pair. Independently verify the display supply and battery contacts before use. |
| 31474c | Restore a matching editable source pair. IC2 and IC2'0 both connect +9V to VCC through different regulator packages. Verify population. |
| c48b8c | Confirm U4. The FTS31XS-U value conflicts with the FT231XS symbol on SSOP20 lands. |
| f32cdc | Confirm U4. The FTS31XS-U value conflicts with the FT231XS symbol on SSOP20 lands. |

## Timing and verification

The first recorded inspection started at 2026-12-27T01:20:43.290+00:00. The latest recorded comparison finished at 2026-12-27T02:19:13.456+00:00. Check seconds sum the recorded initial and final inspection, partition, geometry, original comparison and binding steps. This excludes queueing, interactive review, preflight retries and rendering.

Preflight caught invalid single-member groups and an unresolved nested U3 on 449dd6. Explicit roles resolved these. Two shared bus rows on e175ef and d1a3bf required individual platform roles to preserve their header descriptions. The first fa03be replay differed by the order of the FB2 match warning. Fresh intake restored byte agreement. An earlier 31474c preflight returned 2ae28d9f instead of 26ad4e62. The reason remains unconfirmed. Repeat preflight, independent replay and the staged partition agree on 26ad4e62. All recorded receipt partition digests equal their reviewed preflight and staged digests.

The K15 replay identified two outdated reuse bindings on 14743f after the chip antenna changes on 6a76ad. On 14743f the zero-ohm L2 feeds the U$11 U.FL connector and C9 is TBD. Reclassifying both as RF matching components restored agreement on the controller and C7 ports. The corresponding boundary hashes are `3236b9c0e0eea5f1` and `d59de8f7e9368038`. The L2 and C9 boundaries remain distinct between the two boards because their antenna connections differ.

After generation I verified 1,210 file hashes against the board ledgers. I also compared the generated YAML with all 110 reviewed partitions and 513 header records, including pin assignments and peers. The additional artifact checks took 29.92 seconds in total and ended at 2026-12-27T02:19:25.962+00:00. These checks are separate from the visual review.

The frozen queue SHA-256 is `dd7dcf8bd4afedda27a2ccf0afc526c17fdf5bc9a066db273496cc15509a7037`. Every receipt includes the registry snapshot, partition digest, input hashes, per-block signatures and source evidence.

- K01 receipt SHA-256 `20912b54346da59dca530a2ac0ef3bf2e14c503c2efc297146333d9cb99195ce`
- K02 receipt SHA-256 `571fe6d77759c81a7635fa0ab708978094e460c15263207524c1436f31989865`
- K03 receipt SHA-256 `93810faf026582ca6b92cbaa69c189c63d2a66def43da84fd79b254c4cfb47e4`
- K04 receipt SHA-256 `1d7e2e49e6419f07ccfb613d3994938d0977f4ceb9abadf073cc8f02dcec41c7`
- K05 receipt SHA-256 `9ee01e70fab48c4d3e89e3a3ad3ea13df0182b00c19f9df1f4272e0c48a4b7f2`
- K06 receipt SHA-256 `1fb7763a9fccfae79b35d690c6eee69666dba1d83d1bd7a21feeaf27dcb19e7e`
- K07 receipt SHA-256 `32223b02a08dd9eb6ca0c9bca94840bdcb91a6c136090bcc82ccf36f0921e59d`
- K08 receipt SHA-256 `e936107db8ded4df82bfdec037f5a6cf2be0c30ced04dc180c6acec571c0854b`
- K09 receipt SHA-256 `4bbf4227b417430669cc81a59f83a81b89817534f7a0343d0ba8fd4fa8977ba8`
- K10 receipt SHA-256 `6e0c82519bc883daccc6ddd2e3c23f4629a172e3e53e218edae13ff4886a6f9d`
- K11 receipt SHA-256 `9a6c90204cf11ecd0fd538e87db81579c6a3e1c325a00117499faeb2e7c2e43f`
- K12 receipt SHA-256 `c6286c36f921016126970036f5b3ed9b7d9079e97fe9e8aa8065987b472aeb5e`
- K13 receipt SHA-256 `24b585273daac6fde36cf23b60754246431ea60c5bea6132a6d16f44e63bc56a`
- K14 receipt SHA-256 `6c614af942b47e5994c2e2abb39b0d27ad1918a58d1ee7f302a87a763d0924d0`
- K15 receipt SHA-256 `79f3aec95addebb4e3656b0a9450eab08f4f56be28c5084babf974a19efa8963`
- K16 receipt SHA-256 `44b23a60a41cb97dda626e2c3b5a263ac0da19ddb660c64a0c6a3a46da266b6c`
- K17 receipt SHA-256 `0dec4f8d30008221056ff348609db643dbf0460d18e036be1d7b23d60ce3d005`
- K18 receipt SHA-256 `8baf4192513fb7fe8fa248047e9612fdca35a9b7e2b472e3b1595fb2a5d606b8`
- K19 receipt SHA-256 `398c9b2bd1154179b745b702f8ee3bc839b66eb5a51b49a76b584e68e2136cf0`
- K20 receipt SHA-256 `57dbf1973f0cac842040f11c5b9d17ac33f5a9ef14e4b2e378a127ff297439bf`
- K21 receipt SHA-256 `9b1e600946b2959a2ce6dfd60e4e2ece78c1014c5d60d8214e29f8daeeeeaa2a`
- K22 receipt SHA-256 `b775d6d50f65ca86222f7e716eba2f7ab7f25b03eac074d7cc4b47b1dc151c13`
