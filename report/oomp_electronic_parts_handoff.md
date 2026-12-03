# Parts to add to the OOMP electronics catalogue

**Start with the MCP73831T-2ACI/OT charger, seven resistor-array values and the existing four-pad WS2812B model.** The charger has an explicit ordering code on 27 boards. The seven array values cover 35 verified eight-pad networks. The WS2812B already matches and its missing assets held up 129 model placements.

## Where the numbers came from

The project repository froze 446 completed matching workbooks and 238 completed assembly workbooks at 08:16 GMT on 3 December 2026. “Refs / boards” counts component references and distinct workbooks in that cohort. Several boards can be revisions of one design. Placement counts come from the smaller assembly cohort. Buying or placing a part still requires a compatible, verified variant.

I checked the project catalogue and the local electronics checkout at `379f07560`, including generated part IDs and identity metadata. Recheck the latest population files and manufacturer/supplier aliases before adding a row. Board links below come from the saved project metadata. Each designator points to a concrete example in the source board and its companion schematic.

## First batch

| Work item | Refs / boards | Evidence and acceptance check |
|---|---:|---|
| **MCP73831T-2ACI/OT**, SOT23-5 | 27 / 27 | Full value and five pads. Ten schematics also give LCSC `C424093`. Verify that code, the charge variant and the five pin functions against the ordering table. A further 15 boards say only `MCP73831` and need their own variant evidence. [ESP32-C6 Feather U3][feather] |
| **TL3330AF260QG**, right-angle tactile switch | 6 / 2 | All six carry the same full value, footprint `SPST_TACTILE_RA` and LCSC `C778159`. Verify the contact pairs, actuator height and direction. [MatrixPortal S3 DOWN0][portal] |
| **NCP1117ST50T3G**, regulator | 4 / 4 | Full value with `SOT223-R` and four numbered pads. Verify the tab connection and its number against the source symbol. [Metro THM+LDO U1][metro] |
| **ADXL335**, accelerometer | 1 verified pilot | The corrected matcher exposes `U$4` as a physical item. Its `ADXL335-P` footprint has 17 pads and six named nets. Resolve the orderable suffix, centre pad and axis orientation before choosing a model. [SparkFun ADXL335 U$4][adxl] |

### Four isolated resistors in one package

Extend `working_oomp_populate_resistor_array.py` with the following **0603 × 4 convex, eight-pin** size/value pairs. The ID pattern is `electronic_resistor_array_4_x_0603_convex_<ohms>_ohm_8_pin`. Each reference below passed the new matcher's resistance, package, SMD geometry and schematic-pair checks. The four connections are 1–8, 2–7, 3–6 and 4–5. Board-only records and incomplete schematics are outside these counts.

| Ohms per element | Refs / boards | Source example |
|---:|---:|---|
| 33 | 14 / 2 | [5-inch HDMI Backpack R6][hdmi] |
| 220 | 8 / 3 | [PWM Servo Shield R11][servoshield] |
| 22 | 6 / 1 | [IS31FL3741 matrix R2][matrix] |
| 5,100 | 2 / 2 | [MatrixPortal S3 R10][portal] |
| 47,000 | 2 / 2 | [ESP32 Feather V2 R9][featherv2] |
| 100 | 2 / 2 | [NeoTrellis M4 R10][trellis] |
| 20,000 | 1 / 1 | [TMC2209 breakout R5][tmc] |

Use the existing 0603 × 4, 10 kΩ record as the symbol and land-pattern reference. The catalogue also already covers 4.7 kΩ and 100 kΩ in this package. Together these three existing values accounted for another 70 references that passed the same checks.

The right-angle Qwiic socket is also already catalogued as `electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`. Fifty explicitly right-angle references across 28 boards on `JST04_1MM_RA` passed the reviewed pad checks. Generic values such as `SMD` on that footprint remain a project-side identity review.

### Ordinary passives with missing size/value records

These are observed missing catalogue IDs. Use the existing explicit size/value lists in the resistor or capacitor population file. Record a supplier part only after confirming its rating and tolerance. In particular, the PowerBoost schematic calls out **1%**.

| Package and value | Refs / boards | Expected OOMP ID | Example |
|---|---:|---|---|
| 0603, 240 Ω | 8 / 4 | `electronic_resistor_0603_240_ohm` | [Purpletooth Jamboree R2][purple] |
| 0603, 43 kΩ | 5 / 2 | `electronic_resistor_0603_43000_ohm` | [OpenPIR R5][pir] |
| 0805, 49.9 kΩ | 4 / 2 | `electronic_resistor_0805_49900_ohm` | [PowerBoost 500C R10][powerboost] |
| 0402, 240 Ω | 4 / 3 | `electronic_resistor_0402_240_ohm` | [ATmega128RFA1 Dev Board R3][atmega] |
| 1210, 10 µF | 5 / 4 | `electronic_capacitor_1210_10_micro_farad` | [micro:bit moto:bit C3][motobit] |
| 1210, 100 µF | 4 / 2 | `electronic_capacitor_1210_100_micro_farad` | [NeoTrellis M4 C7][trellis] |

## LEDs with the largest visible impact

| Work item | Refs / boards | What the source establishes and what to verify |
|---|---:|---|
| **Existing 5050 WS2812B**, footprint and 3D assets | 129 missing placements / 3 | Keep ID `electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w`. Its electronics folder contains footprint documentation but no machine-solder footprint or STEP model. Verify the four-pad numbering, data-in corner, body origin and lens side, then publish the footprint/model pair on this ID. [NeoMatrix 8×8 LED15][neo8] |
| `RGBLED_CA_2121` / `RGBLED_2121` | 117 / 1 | One matrix uses 117 identical four-pad LEDs. Board pad names are A, B, G and R. Identify the common-anode device from the BOM and check channel order and the visible corner marking. [IS31FL3741 matrix LED1][matrix] |
| `WS2812B3535` / `LED3535` | 74 / 11 | Four pads. One schematic supplies LCSC `C5183448`. Verify the package drawing, signal order and emitting face. A separate `LED3535_FULLPADS` signature accounts for another 10 refs on six boards and needs a land-pattern comparison. [Circuit Playground Express LED1][cpx] |
| `WS28115050` / `WS28115050` | 53 / 4 | All 53 have six numbered pads. Identify the actual six-pad part from the original design/BOM, including duplicated or unused pins. The four-pad WS2812B above has a different pin count. [Breadboard NeoPixel LED1][breadneo] |
| `WS2812B_SK6805_1515` / `SK6805_1515` | 15 / 15 | Four pads and ten occurrences of LCSC `C2890035`. Resolve the mixed schematic name against that supplier record and verify pin 1. [CH552 QT Py LED1][ch552] |

For the sixteen `NEO3535_REVERSE` references on four boards, compare the existing `electronic_led_3535_rgb_sk6812_opsco_optoelectronics_sk6812mini_e` first. If the aperture, emitting face and pin map agree, return the verified alias to the project matcher.

## Next identities to investigate

| Board signature | Refs / boards | Evidence needed |
|---|---:|---|
| `MBR0530`, `MBR120`, `MBR0540` on `SOD-123` | 15 / 5, 13 / 10, 8 / 8 respectively | Separate the three values and confirm orderable suffix, polarity and land pattern. A solar charger explicitly says `MBR120VLSFT1G` at D1. Three additional `MBR120` references use `SOD-123FL`. [E-Ink FeatherWing D1][eink] · [Circuit Playground D1][cpx] · [TFT Friend D2][tft] · [Solar Charger D1][solar] |
| `KMR2` on `BTN_KMR2_4.6X2.8` | 24 / 16 | Obtain exact switch height, force and contact pairs. Another 16 refs on seven boards say `KMR2` on an `RKB2` footprint. Compare those drawings independently. [Adalogger FeatherWing SW1][adalogger] |
| `PCA9685` on `TSSOP28` | 6 / 6 | Resolve the 28-pin ordering code and confirm the board orientation. [PWM Servo Driver U1][servo] |
| `MAX17048` on `DFN-8`, `MAX17048/T` on `TDFN8_2X2MM` | 5 / 5 and 4 / 4 | Both footprints have nine numbered pads. The first group supplies SparkFun `IC-12551`. Check the exposed pad and exact ordering suffix before consolidating entries. [ESP32-C6 Feather X2][feather] |

Two apparent capacitor gaps need BOM evidence first. Eleven 1206, 100 µF misses coexist with an existing 6.3 V, 20% entry. Twenty-one 3216, 10 µF tantalum misses have a matcher-proposed 16 V rating, while a 10 V AVX variant exists. Check the source voltage and dielectric before creating or approving either identity.

## Returning a completed part

1. Follow [Adding components](https://github.com/oomlout/oomp_electronic_version_5/blob/main/ADDING_COMPONENTS.md). Put identity data in the relevant population file, add verified supplier/manufacturer evidence and run `python action_generate.py --filter <oomp-id> --exact` from the electronics checkout.
2. For a modeled part, verify symbol pins against footprint pads and the actual source board. Provide the machine-solder footprint under `parts/<oomp-id>/data/kicad/machine_solder/` plus a resolvable model with its reviewed transform. A native STEP belongs at `parts/<oomp-id>/data/model_3d.step`. Check pin 1, polarity, mating direction or emitting face as applicable.
3. Return the OOMP ID, manufacturer or supplier evidence, supported board value/footprint pair and an example designator. Flag variants still requiring review. The project maintainer can refresh the text catalogue with `python action_sync_component_catalog.py --source ../oomp_electronic_version_5`. The matcher already constructs the array and ordinary passive IDs above. New ICs, switches and LEDs can require a footprint-qualified alias as well. Rerun matching and assembly on the cited workbook and check the actual ID and placement. The shared electronics checkout supplies the models.

[feather]: https://github.com/adafruit/Adafruit-ESP32-C6-Feather-PCB/blob/main/Adafruit%20Feather%20ESP32-C6.brd
[portal]: https://github.com/adafruit/Adafruit-MatrixPortal-S3-PCB/blob/main/Adafruit%20MatrixPortal%20S3.brd
[metro]: https://github.com/adafruit/Adafruit-METRO-328-PCB/blob/master/Metro%20THM%2BLDO%20Rev%20B.brd
[adxl]: https://github.com/sparkfun/ADXL335_Breakout/blob/master/Hardware/ADXL335_Breakout.brd
[hdmi]: https://github.com/adafruit/Adafruit-5-HDMI-Backpack-PCB/blob/master/Adafruit%205in%20HDMI%20Backpack.brd
[servoshield]: https://github.com/adafruit/Adafruit-16-channel-PWM-Servo-Shield/blob/master/Adafruit%20PWM%20Servo%20Shield.brd
[matrix]: https://github.com/adafruit/Adafruit-IS31FL3741-PCB/blob/main/Adafruit%20IS31FL3741%20Matrix.brd
[featherv2]: https://github.com/adafruit/Adafruit-ESP32-Feather-V2-PCB/blob/main/Adafruit%20ESP32%20Feather%20V2.brd
[trellis]: https://github.com/adafruit/Adafruit-NeoTrellis-M4-PCB-and-Enclosure/blob/master/Adafruit%20NeoTrellis%20M4.brd
[tmc]: https://github.com/adafruit/Adafruit-TMC2209-Breakout-PCB/blob/main/Adafruit%20TMC2209%20Stepper%20Motor%20Driver.brd
[purple]: https://github.com/sparkfun/Purpletooth_Jamboree/blob/master/Hardware/Purpletooth_Jamboree.brd
[pir]: https://github.com/sparkfun/OpenPIR/blob/master/Hardware/SparkFun-OpenPIR-NCS36000.brd
[powerboost]: https://github.com/adafruit/Adafruit-PowerBoost-500-Charger-PCB/blob/master/Adafruit%20PowerBoost%20500C.brd
[atmega]: https://github.com/sparkfun/ATmega128RFA1_Dev/blob/master/hardware/ATmega128RFA1-DevBoard.brd
[motobit]: https://github.com/sparkfun/Micro_Bit_Moto_Bit/blob/master/Hardware/SparkFun_Micro_Bit_Moto_Bit.brd
[neo8]: https://github.com/adafruit/Adafruit-NeoPixel-8x8-Matrix/blob/master/Adafruit_NeoMatrix_8x8%20v2.brd
[cpx]: https://github.com/adafruit/Adafruit-Circuit-Playground-Express-PCB/blob/master/Adafruit%20Circuit%20Playground%20Express.brd
[breadneo]: https://github.com/adafruit/Adafruit_Breadboard_NeoPixel_PCB/blob/master/Adafruit_Breadboard_NeoPixel.brd
[ch552]: https://github.com/adafruit/Adafruit-CH552-QT-Py-PCB/blob/main/Adafruit%20CH552%20QT%20Py.brd
[eink]: https://github.com/adafruit/Adafruit-E-Paper-Display-Breakout-PCBs/blob/master/Adafruit%202.13in%20Tri-Color%20eInk%20FeatherWing.brd
[tft]: https://github.com/adafruit/Adafruit-40-pin-TFT-Friend/blob/master/Adafruit%2040pin%20TFT%20friend.brd
[solar]: https://github.com/adafruit/USB-DC-Solar-Lithium-Ion-Polymer-charger/blob/master/Adafruit%20MCP73871%20Solar%20Charger%20v4.brd
[adalogger]: https://github.com/adafruit/Adafruit-Adalogger-FeatherWing-PCB/blob/master/adalogger%20featherwing.brd
[servo]: https://github.com/adafruit/Adafruit-16-Channel-PWM-Servo-Driver-PCB/blob/master/Adafruit%20PCA9685.brd
