# Wave H visual review

All five contact sheets and all 87 functional diagram pages across 67 boards passed static review after repairs. The [review record](H-visual.json) lists each board, inspected pages, hashes, prior checks, findings and timings.

## Corrections checked

* Six H01 diagrams printed question marks in pin ranges or polarity labels. The regenerated sheets preserve the ranges, T−, IP− and −IN with ASCII hyphens. The question marks on the ADXL33X and LP298XS cards on ff6864 reflect the saved labels.
* The ACS723 diagram on e9043f retains J1 and J2 as electrical standoffs. The header table now lists only J3 and JP3. The duplicated ADXL362 name on 1ee3a8 and truncated reflectance heading on abd0ec were corrected.
* The first revised MAX31850 footer ended before its jumper warning. The final b77209 PDF states that SJ1–4 copper overlaps the centre and GND lands and that cuts and continuity remain unverified. The board README, viewer and analysis preserve the full note. README_AI links to the analysis.
* I reopened the ADXL335 and all fourteen MQ diagrams after the design links changed. Their 59 cards now link to the corresponding 43ba0d and 8a0ace design families. A contact sheet changed during the H04 check. I discarded that attempt and repeated it after the checkpoint.

## Preview observations

| Contact sheet | Boards | Pages | Observations |
|---|---:|---:|---|
| [H01](../contacts/H01.png) | 15 | 17 | The ADXL335 now points to the 43ba0d design. The ACS723 pages separate IP+ and IP- from the amplified output. The gas sensor footer preserves its conversion warning. |
| [H02](../contacts/H02.png) | 15 | 21 | The ADXL362 separates the SPI and interrupt headers. Five Sensor Board pages retain distinct signal and connection names across all eight sections. SHT1x identifies two-wire serial access. |
| [H03](../contacts/H03.png) | 15 | 17 | The soil sensor marks the optional header and reversed outer pins. The analog Hall page preserves the SI7211 and SI7201 conflict. Both MQ138 titles keep their own project IDs. |
| [H04](../contacts/H04.png) | 15 | 19 | The reflectance heading fits. The IMU separates primary and auxiliary buses across three pages and explains the SPI limitation with JP2 grounded. The PMS7003 page distinguishes host and sensor headers. |
| [H05](../contacts/H05.png) | 7 | 13 | The ultrasonic page identifies the source overlay and separates trigger and echo from I²C. The HX711 labels the clock/data pair separately from channels A and B. The PIR board distinguishes direct and timed outputs. |

## Static checks and limits

Each first-page PNG matched its PDF rendering and its tile in queue order. I checked 358 block cards, 2,234 ordered PDF links and their local navigation folders, 422 shared-net rows, 959 matrix markers and 2,443 plotted pad centres. I reconstructed 2,554 pad positions from converted PCB files, including 1,526 pads on rotated footprints. The largest coordinate discrepancy after a common origin adjustment was 0.000049 mm.

I checked both READMEs on every board against 105 header rows and 406 pin assignments. The 252 signal rows matched 360 direct contacts, 182 passive branches, 15 axis assignments and the recorded whole-net segment lengths. I decoded the 67 embedded schematic images and checked all 814 reference locations against sheet bounds. Long lists and descriptions can end in ellipses. The viewer retains the complete text.

The diagrams use the generated status “proposed” throughout. The review ledger records electrical disposition separately. The two source overlay notices are visible on 9cd6a6 and 15a576. Browser interaction, remote availability, physical continuity and hardware operation were outside this static review.

Elapsed time from the first automated check to the final hash pass was 496.9 seconds, including waits and retests. The review record includes individual stage times.
