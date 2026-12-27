# Five-board drawing pilot

[Contact sheet](contact.png) · [Atlas](../../navigation/atlas/README.md) · [Commands and evidence rules](../../boards/board_atlas/README.md)

The contact sheet reads left to right from component identification through supply labels, communication labels, schematic detail and possible decoupling. Each linked guide has five printable A4 vector pages. The adjacent evidence records give the source hashes and exact pads selected for each overlay.

| Board guide | Evidence | Observation |
|---|---|---|
| [ADXL345 STEMMA QT](../../parts/oomp_project_github_adafruit_adafruit_adxl345_pcb_adxl345_stemma_qt_current/oomp_normalized/presentation/atlas/guide.pdf) | [Pads](../../parts/oomp_project_github_adafruit_adafruit_adxl345_pcb_adxl345_stemma_qt_current/oomp_normalized/presentation/atlas/evidence.json) | The project title says ADXL345 while U1 is ADXL343 in the saved BOM. Keep both identifiers visible. Multiple ICs share the same capacitor nets. |
| [Flora TSL2561](../../parts/oomp_project_github_adafruit_adafruit_flora_tsl2561_lux_sensor_pcb_adafruit_flora_tsl2561_lux_current/oomp_normalized/presentation/atlas/guide.pdf) | [Pads](../../parts/oomp_project_github_adafruit_adafruit_flora_tsl2561_lux_sensor_pcb_adafruit_flora_tsl2561_lux_current/oomp_normalized/presentation/atlas/evidence.json) | The circular outline and perimeter pads are visible. Treat the SDA and SCL pair as an interface hint. |
| [MAX98357 amplifier](../../parts/oomp_project_github_adafruit_adafruit_max98357_i2_s_amp_breakout_adafruit_max98357_breakout_current/oomp_normalized/presentation/atlas/guide.pdf) | [Pads](../../parts/oomp_project_github_adafruit_adafruit_max98357_i2_s_amp_breakout_adafruit_max98357_breakout_current/oomp_normalized/presentation/atlas/evidence.json) | BCLK and LRCLK are consistent with I2S. C4 and C5 are on output nets and are excluded from the supply detail. |
| [Dead On RTC DS3234](../../parts/oomp_project_github_sparkfun_dead_on_rtc_dead_on_rtc_ds3234_breakout_current/oomp_normalized/presentation/atlas/guide.pdf) | [Pads](../../parts/oomp_project_github_sparkfun_dead_on_rtc_dead_on_rtc_ds3234_breakout_current/oomp_normalized/presentation/atlas/evidence.json) | The rear battery overlaps the front IC in projection. Front pads take priority. C1 is recorded as 22pF across VCC and GND. Its role needs confirmation. |
| [Slider potentiometer easyC](../../parts/oomp_project_github_soldered_electronics_slider_potentiometer_breakout_with_easy_c_hardware_design_input_slider_potentiometer_easyc_current/oomp_normalized/presentation/atlas/guide.pdf) | [Pads](../../parts/oomp_project_github_soldered_electronics_slider_potentiometer_breakout_with_easy_c_hardware_design_input_slider_potentiometer_easyc_current/oomp_normalized/presentation/atlas/evidence.json) | The enlarged detail isolates C3 on 3V3 and GND. C1 and C2 share output labels and are excluded. |

## Pilot checks

- Visually inspected the 25 page previews. Expanded schematic crops, enlarged capacitor views and corrected the front-to-back drawing order.
- Rechecked PCB, routing features, schematic netlist and PDF hashes. Matched pad numbers literally. This check cannot establish voltage, wire direction or circuit operation.
- Forced a fresh rendering of all five guides, then used the incremental path. The 168 compared outputs, including the pilot status records, reports and navigation, retained identical SHA-256 hashes and modification times.
- The search and comparison smoke test executes the bundled JavaScript using a small DOM stub. Browser-specific rendering is still a separate check.

## Decisions before wider generation

1. Should a supply-to-ground capacitor appear as a candidate when the saved value is unusual, or should it stay in the evidence list only?
2. Should a shared-rail capacitor list every matching IC, or should the nearest matches appear first with the others in the evidence record?

The current pilot preserves unusual values and lists all matching pairs. Before expanding, add pagination for dense boards, sheet selection for hierarchical designs and inspection of additional boards with back-mounted parts. No human sign-off is recorded here.
