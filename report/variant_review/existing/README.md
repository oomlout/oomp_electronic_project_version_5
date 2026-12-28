# Existing OOMP parts under review

All **822 placements on 215 boards** from [the existing-part shortlist](../../oomp_next_component_additions.yaml) still return unmatched in a read-only matcher replay. The strongest family rule covers 60 SK6805 placements on 36 boards. The next useful change is explicit pin mapping for 150 Adafruit APA102 placements. Neither change has been applied.

[Per-placement decisions](placements.csv) · [Source hashes, local pad measurements and net comparisons](evidence.json) · [Full-size LED comparison](led_pinouts.png)

![Comparison of source LED lands and catalogue machine-solder footprints](led_pinouts.png)

## What to do first

| Source group | Boards | Placements | Recommended action |
|---|---:|---:|---|
| SK6805_1515 | 39 | 63 | Trial a front-side family rule for 60. Check three mirrored placements separately. |
| APA102_2020 | 12 | 150 | Translate pin numbers by role. Preserve original copper and check the extra catalogue lands. |
| APA102-2020 | 4 | 184 | Keep a distinct layout. The centre contacts are power and ground. |
| LED3535 | 33 | 148 | Identify the actual revision and polarity before linking to the Mini V6. |
| CONN-14122 | 90 | 101 | Preserve two candidates. Seek an original supplier code or drawing. |
| SWCH-14139 | 50 | 82 | Establish the tall switch order, review pad width and inspect S2 on the barcode scanner. |
| DIO-11623 | 44 | 60 | Resolve the BAT20J manufacturer in the component library. |
| PRTR5V0U2F | 31 | 34 | Review the SOT886 land pattern against the manufacturer drawing. |

Board counts overlap. Each placement appears once. A family link describes the component in the design. It cannot authorize a footprint replacement, supply an order code or certify hardware operation.

## LED evidence

**SK6805.** The [SK6805-EC15](https://oom.lt/electronic_led_1515_rgb_sk6805_opsco_sk6805_ec15) drawing on pages 4–5 uses DIN, VDD, DOUT and GND on pins 1–4. The source uses that order. Pad centres differ by 0.025 mm on each axis. The 0.50 mm square lands differ by 9.1% from the 0.55 mm drawing. The 60 front-side placements have distinct connected inputs and rails, named net corroboration and no net disagreement. An unused DOUT is allowed at the end of a chain. Of these, 47 explicitly specify C2890035.

Pages 5–6 of the local EC15 datasheet give a 3.7–5.5 V range. The [5×5 grid](../../../parts/oomp_project_github_adafruit_adafruit_5x5_neo_pixel_grid_bff_pcb_adafruit_5x5_neo_pixel_grid_bff_current/README.md) accounts for all 25 front-side placements labelled +5V. All 25 also specify C2890035. Another 19 have a 3.3 V label, including 15 carrying that same supplier code. The other 16 front-side supply nets lack an explicit voltage. Keep the supplier evidence and the voltage warning together. Net labels are not measurements.

**APA102.** Both groups have coherent paired clock and data routing. The Adafruit devices have 138 direct links to another LED in this group. The SparkFun devices have 180. In every such link the clock and data outputs reach the same next device. The [catalogue module](https://oom.lt/electronic_led_2020_rgb_apa102_led_color_apa102_2020) has six numbered terminals and eight physical lands. Two additional lands share VDD and GND. Compare the local drawing on page 2.

| Adafruit pad | Role | Catalogue pin |
|---|---|---|
| 1 | Data out | 3 |
| 2 | Clock out | 2 |
| 3 | VDD | 1 |
| 4 | Ground | 6 |
| 5 | Clock in | 5 |
| 6 | Data in | 4 |

With that translation the six outer land centres differ by at most 0.15 mm per axis and dimensions by at most 30%. The two extra lands prevent a direct eight-land match. The SparkFun DIO-13883 pattern has power and ground between its data and clock terminals. Rotating the six outer catalogue positions cannot put their supply pins in those middle positions. Never collapse the two footprint names by punctuation alone.

**3535.** The [Mini V6](https://oom.lt/electronic_led_3535_rgb_ws2812b_worldsemi_ws2812b_mini_v6) drawing on page 2 assigns VDD, DOUT, VSS and DIN to 1–4. All 98 available schematic maps instead assign DI, VDD, DO and GND. Fifty placements lack schematic pins. Even after accounting for side, a simple numbering alias would change the physical role layout. The 1.00 mm rectangular lands are 44.4% narrower than the 1.80 mm oval reference. On [Feather RP2040](../../../parts/oomp_project_github_adafruit_adafruit_feather_rp2040_pcb_adafruit_feather_rp2040_current/README.md), LED1 supplies [C5183448, SK6812MINI-B-012](https://www.lcsc.com/product-detail/C5183448.html). Preserve this evidence separately from the WS2812B label.

## Other parts

**USB-C.** The [HRO drawing](https://oom.lt/electronic_connector_usb_c_surface_mount_16_pin_korean_hroparts_elec_typec31m12) on page 1 and [Shou Han drawing](https://oom.lt/electronic_connector_usb_c_surface_mount_16_pin_shou_han_type_c_16pin_2md_073) on page 6 both show the observed sequence of twelve signal lands with merged power and ground contacts. All 101 PCB maps pair the two D+ lands and the two D− lands consistently, with both pairs unused on five boards. CC1 and CC2 are distinct and both SBU pads are unused. There are 15 measured layouts. Seven placements lack schematic pins. Check the shell slots, locating holes and edge datum before resolving a target. The shared signal pattern cannot distinguish the supplier.

**Switch.** The [TS-1187A](https://oom.lt/electronic_switch_tactile_surface_mount_xkb_connection_ts_1187a_b_a_b) drawing on page 1 gives 1.00 × 0.75 mm pads. The source uses 1.524 × 0.762 mm. The width difference is 52.4% even though the centre offset is only 0.206 mm on X. Fifty-five placements have two connected pairs, and 27 leave pads 2 and 4 open. On the [2D barcode scanner](../../../parts/oomp_project_github_sparkfun_2_d_barcode_scanner_breakout_2_dbarcode_scanner_current/README.md), S2 swaps GND and SCAN_TRIGGER between schematic pins 1 and 3 and the PCB. Check this numbering separately. A symmetric switch can still operate with its two sides exchanged.

**BAT20J.** All 60 have distinct A and C nets. Four lack schematic pins and four are on the back. The [current ID](https://oom.lt/electronic_diode_schottky_sod_323_infineon_bat20j) embeds Infineon, lacks a local datasheet and has no manufacturer order field. [ST lists BAT20JFILM](https://www.st.com/en/diodes-and-rectifiers/bat20j.html) and its [drawing and order table](https://www.st.com/resource/en/datasheet/bat20j.pdf#page=5) identify SOD-323. Source pad height is 0.83 mm versus 0.45 mm in the local module. Review the manufacturer and package while preserving the existing public ID.

**PRTR5V0U2F.** All 34 have six distinct PCB nets and ground on pin 2. Thirty-three have schematic corroboration. The [catalogue part](https://oom.lt/electronic_diode_tvs_array_sot_886_nexperia_prtr5v0u2f_115) uses the SOT886 pin map on page 2. The signal paths are 1–6 and 3–4, with supply on 5. The machine-solder module uses 0.325 mm lands. Pin 1 measures 0.61 mm on the boards and the others 0.56 mm. The largest difference is 87.7%. Check the [Nexperia reflow drawing](https://assets.nexperia.com/documents/package-information/SOT886.pdf#page=3) against both before considering a package-specific rule.

## Scope and checks

The replay used the project and reference pairs under `check_existing_parts_first`. It verified source manifest hashes, converted PCB digests and saved component evidence against the published matches. The evidence file records catalogue hashes, the original analysis digest, pad coordinates in footprint-local millimetres, schematic names and net comparisons. An agreement count can include power nets alone. It does not establish every unnamed signal.

The isolated SK6805 test used the reviewed source symbol and footprint, front-side pin positions, supplier consistency when supplied, named net corroboration, distinct data and power nets, and the [shared probable limits](../../../config/component_matching/switch/working.yaml). For each positive example, six separate mutations changed the board side, land size, pad numbering, supplier code, net disagreement flag or net equality. All 360 were rejected. These are synthetic regression checks. No automatic decisions, board outputs or library entries were changed.
