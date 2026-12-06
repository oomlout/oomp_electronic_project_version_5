# OOMP matching audit and catalogue priorities

**6 December 2026, 23:06 GMT.** The 904 published board reports contain **17,999 matched, 6,968 unmatched and 2 explicitly blocked references**. Another 41,703 were already excluded. That gives a 72.1% match rate across 24,969 eligible references. The new footprint rules below could remove 179 unmatched references on 38 boards. The six strongest catalogue candidates cover a separate 137 placed references.

## What the logs show

Across 967 board folders, the latest finished match log for each board showed 562 unchanged skips, 342 successful runs and one failure. There was no finished match log in 62 folders. A further run was in progress during the scan, so the counts use the latest finished log per board. Retries contribute once. The earlier Calculator2 Rounded publication error was followed by a successful rerun.

The SparkFun XRP controller failed before matching. Its converted root schematic refers to a missing `peripherals.kicad_sch`. Restore the sheet at the referenced path and rerun that board before including it in catalogue demand. [Board log](../../parts/oomp_project_github_sparkfun_spark_fun_xrp_controller_spark_fun_xrp_controller_current/log/run-20261206-204913-853-284368.log)

## Which parts to add first

Priority follows identity confidence first, then the number of distinct board folders with a saved PCB placement, then reference count. This favors a reusable part over a large LED array on one design. Board variants can count separately. Each example links to the published board evidence. The accompanying JSON lists every counted reference, footprint and pad count. [Reference evidence](evidence.json)

The shortlist uses the project catalogue and the local OOMP Electronic checkout at `379f07560`. I checked part names, identity metadata and population definitions for the named candidates. These are opportunities for catalogue coverage. Final acceptance still requires the electrical identity and numbered pads to agree.

### Named parts with the strongest evidence

| Priority | Candidate | Boards | Placed refs | What to verify | Example |
|---:|---|---:|---:|---|---|
| 1 | MCP73831T-2ACI/OT | 49 | 49 | Exact charger ordering code. Check symbol pin mapping. Another 33 boards say only MCP73831 and need variant evidence. | [U3](../../parts/oomp_project_github_adafruit_adafruit_charger_bff_pcb_adafruit_lipoly_charger_bff_current/oomp_normalized/presentation/unmatched_parts.json) |
| 2 | DMG2305UX-7 | 24 | 37 | The SparkFun symbol names the MOSFET even where the displayed value gives only electrical ratings. Map G, S and D. | [Q5](../../parts/oomp_project_github_sparkfun_micro_mod_function_ethernet_w5500_micro_mod_ethernet_function_board_w5500_current/oomp_normalized/presentation/unmatched_parts.json) |
| 3 | PRTR5V0U2F | 19 | 20 | USB protection array. The catalogue has PRTR5V0U2X in SOT-143. Check the F package drawing and symbol pins. | [D1](../../parts/oomp_project_github_sparkfun_lte_cat_m1_shield_lte_cat_m1_shield_sara_r4_current/oomp_normalized/presentation/unmatched_parts.json) |
| 4 | MBT3904DW1T1 | 14 | 15 | Source identifies a dual transistor. Verify the six-pin map and ordering suffix. The single MMBT3904 record cannot cover it. | [Q2](../../parts/oomp_project_github_sparkfun_esp32_thing_esp32_thing_current/oomp_normalized/presentation/unmatched_parts.json) |
| 5 | NCP1117ST50T3G | 8 | 8 | Exact 5 V regulator code in the value. Confirm the tab and output pin on the reflow footprint. | [U1](../../parts/oomp_project_github_adafruit_adafruit_grand_central_pcb_adafruit_grand_central_m4_express_current/oomp_normalized/presentation/unmatched_parts.json) |
| 6 | XC6222B331MR-G | 6 | 8 | Exact regulator code and five-pin footprint. Verify enable polarity and pin numbering. | [U3](../../parts/oomp_project_github_sparkfun_spark_fun_audio_codec_breakout_wm8960_stereo_audio_codec_breakout_wm8960_current/oomp_normalized/presentation/unmatched_parts.json) |

Microchip lists the exact charger in five-lead SOT-23. Diodes lists the -7 MOSFET ordering code and terminal assignment. [Microchip MCP73831](https://www.microchip.com/en-us/product/mcp73831) · [Diodes DMG2305UX datasheet](https://www.diodes.com/datasheet/download/DMG2305UX.pdf)

### Highest-return variant and footprint investigations

| Priority | Candidate | Boards | Placed refs | What to verify | Example |
|---:|---|---:|---:|---|---|
| 1 | CUSB31-CFM2AX-01-X USB-C receptacle | 61 | 61 | Recover the supplier drawing and orderable suffix. Compare contacts, shell stakes and board cutout with the existing USB-C connectors. | [X2](../../parts/oomp_project_github_adafruit_adafruit_bq24074_pcb_adafruit_bq24074_current/oomp_normalized/presentation/unmatched_parts.json) |
| 2 | KMR2 tactile switch | 58 | 73 | Resolve force, grounding option and land pattern. RKB2, slim and conflicting 6 mm records are outside this count. | [SW1](../../parts/oomp_project_github_adafruit_adafruit_adalogger_feather_wing_pcb_adalogger_featherwing_current/oomp_normalized/presentation/unmatched_parts.json) |
| 3 | MIC5225 3.3 V regulator | 38 | 38 | Recover the 3.3 V orderable suffix and check the five leads. Other output voltages require separate records. | [IC1](../../parts/oomp_project_github_adafruit_2_8_tft_breakout_pcb_adafruit_2_8_tft_breakout_current/oomp_normalized/presentation/unmatched_parts.json) |
| 4 | 4UCON 20329 micro-USB connector | 34 | 34 | Compare original and V2 shell lands with the 20329 drawing and existing RocketScream connector. Slim, narrow and conflicting Mini-B values are outside this count. | [X2](../../parts/oomp_project_github_adafruit_adafruit_5_hdmi_backpack_pcb_adafruit_5in_hdmi_backpack_current/oomp_normalized/presentation/unmatched_parts.json) |
| 5 | SK6805 1515 addressable LED | 28 | 28 | Resolve the orderable 1515 variant, emitting face, data direction and pad order. | [LED1](../../parts/oomp_project_github_adafruit_adafruit_ch552_qt_py_pcb_adafruit_ch552_qt_py_current/oomp_normalized/presentation/unmatched_parts.json) |
| 6 | MBR120 in SOD-123 | 24 | 28 | Resolve the diode suffix, polarity and termination. SOD-123FL and explicitly suffixed parts are separate checks. | [D1](../../parts/oomp_project_github_adafruit_adafruit_circuit_playground_express_pcb_adafruit_circuit_playground_express_current/oomp_normalized/presentation/unmatched_parts.json) |
| 7 | DMG2307L MOSFET | 18 | 18 | Resolve the ordering suffix and gate, source and drain pins. | [Q1](../../parts/oomp_project_github_sparkfun_blynk_board_esp8266_spark_fun_blynk_board_esp8266_current/oomp_normalized/presentation/unmatched_parts.json) |
| 8 | DMG3415U in SOT-23 | 16 | 21 | Start with the -7 examples and compare the rotated pads. Keep the DFN version separate. | [Q1](../../parts/oomp_project_github_adafruit_adafruit_drv8833_motor_driver_breakout_pcb_adafruit_drv8833_current/oomp_normalized/presentation/unmatched_parts.json) |
| 9 | MAX17048 battery gauge | 15 | 15 | Check package dimensions and exposed pad before pooling the DFN board footprints. | [X2](../../parts/oomp_project_github_adafruit_adafruit_esp32_c6_feather_pcb_adafruit_feather_esp32_c6_current/oomp_normalized/presentation/unmatched_parts.json) |

The CUSB31 name comes from the Adafruit land pattern. KMR2 is a switch series with multiple actuation forces and grounding options. Those two investigations reach the most boards, but a single orderable record may cover only a subset. [Adafruit source schematic](https://github.com/adafruit/Adafruit-USB-C-Downstream-Breakout/blob/master/Adafruit%20USB%20Type%20C%20Downstream%20Breakout%20rev%20B.sch) · [C&K KMR2 datasheet](https://www.littelfuse.com/assetdocs/littelfuse-ck-tactile-kmr2-series-datasheet?assetguid=f782bfc7-b600-4ab5-8c8d-a2a094a642e3)

## Which footprints to exclude

Start with the EasyDriver's `TP1`. Its `TP_15TH` footprint has one plated pad named `P$1` connected to `VREF`. The extractor treats `P$` as a mechanical pad prefix. The footprint then reaches the mounting-hole return in `_is_physical_component` before the existing test-point rule can exclude it. Evaluate a narrowly identified bare probe pad first, and retain drill geometry for mechanical reporting. This accounts for 33 placements on 10 boards. [Extractor](../../kicad_agents/kicad_processing_agent.py) · [Matcher](../../kicad_agents/oomp_matching_agent.py)

Use a named PCB footprint together with the observed pad structure. The following counts include only unresolved references with saved geometry that passes the stated checks. Keep these features in the board explorer and record a specific exclusion reason in matching logs.

| Feature | Boards | Refs | Identification and boundary | Observed PCB footprint |
|---|---:|---:|---|---|
| Elastomer key contact | 2 | 48 | Two copper switch electrodes. Account for a shared rubber keypad separately at assembly level. | `ELAST_PAD_SQUARE_10MM_4X4WIDE` |
| Bare plated test point | 10 | 33 | Check the single probe pad before the mounting-hole shortcut. Keep fitted test loops and clips eligible. | `TP_15TH` |
| Solder jumper | 7 | 23 | Two exposed SMD lands on the named jumper footprint. Keep fitted shunts, pin headers and 0-ohm links eligible. | `SJ` |
| Perfboard hole | 1 | 17 | An individual hole in a prototyping area. | `PERFHOLE` |
| Panel mouse bite | 1 | 14 | Two non-plated breakaway drills. The small signal pad in this imported footprint can have a net. | `MOUST-BITE-1-(2_HOLES)` |
| LilyPad sew contact | 2 | 13 | Require the SEWTAP-NOHOLE symbol and a saved empty pad list. The separately soldered SMT nut remains a component. | `PETAL-NOHOLE-2SIDE` |
| Product identification mark | 6 | 12 | One unconnected mark in the paste or silk identification footprint. | `PRODUCT_IDENT_PASTE_NO-SILK` |
| Printed RF antenna | 7 | 7 | Require the trace-antenna footprint and feed pad. Chip antennas and SMA or U.FL connectors remain components. | `TRACE_ANTENNA_2.4GHZ_25.7MM` |
| Pogo fixture contact | 1 | 7 | A single board contact for an external pogo pin. A populated spring pin needs its own match. | `1X01_POGOPIN_PAD_NOSILK_1SIDE_SQUARE` |
| USB wire solder lands | 3 | 3 | Exposed wire lands with USB signals. Retain the 16-contact USB connector footprints containing PADS in their name. | `USB-SOLDER-PADS` |
| Capacitive touch electrode | 2 | 2 | Sense and guard electrodes on the board. The touch controller is a separate purchased part. | `CAPTOUCH_SIMPLE_12.5MM` |

Keep the broad labels under review. `USB-C-16P-2LAYER-PADS` is a connector, `SMT_NUT_3MM` is fitted hardware, and `ANT_2450AT18B100` is a chip antenna. A bare `PADS-8` breakout row can also accept a header. Require assembly or BOM evidence before suppressing those rows. A repeated footprint or a reference beginning `U$`, `SJ` or `TP` cannot establish procurement intent on its own.

Use regression pairs when implementing the rules. Pair a plated probe pad with a fitted test loop, a printed antenna with a chip antenna, and a solder jumper with a fitted header. Also review the BeagleBone Proto Board's excluded `U$2` (`BEAGLEBONE_SHIELD` with the value `BEAGLEBONE_OUTLINE`). It was flagged for multiple named nets. Check the header BOM before relying on the word `outline`.

## Catalogue entries and aliases to review before creating parts

| Board identity | Boards | Refs | Action |
|---|---:|---:|---|
| Generic microSD sockets | 43 | 43 | The catalogue has friction-fit and push-push sockets. Compare the mechanism, shield anchors and switch contacts before adding another socket. |
| AP2127K-3.3 | 26 | 27 | Compare with the existing Diodes AP2127K-3.3TRG1 and add a verified alias. |
| BAT20J | 21 | 25 | The catalogue already has an Infineon BAT20J record. Check manufacturer and pin polarity before accepting the SparkFun symbol. |
| TC33X-2-103E | 19 | 19 | The exact ID exists under through_hole. Resolve the catalogue mounting description against the board footprint before mapping. |
| PMEG4005EJ | 16 | 21 | An existing BAT54W record lists this value as an alias. Audit that electrical substitution before deciding whether a distinct PMEG record is required. |

The AP2127K and BAT20J examples alone account for 52 unresolved references. Review those aliases alongside the new-part work. The remaining unmatched population includes unidentified values, package conflicts and lower-frequency parts. Only the named groups above have been prioritized in this pass.
