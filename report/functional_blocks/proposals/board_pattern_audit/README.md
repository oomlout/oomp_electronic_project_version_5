# Board patterns by purpose

[Current navigation](../../../../navigation/board_pattern/README.md) · [All 472 assigned paths](paths.csv) · [All 1,883 boards](boards.csv)

**Proposal only.** The 113 first-level labels can fit into 24 families, with 45 projects held for review outside the taxonomy. That removes 89 menu choices (79%). It keeps every project, source ID and example available for comparison. The numbers below model the first level. They do not predict the final number of child parts.

## What should a board pattern tell me?

Start with the job somebody would buy the board to do. Add a child when the measurement, output or circuit changes what a designer would compare. Use the existing interface, connector and form-factor records to filter examples. Keep shield, adapter, evaluation board, array, breakout, host, vendor and bus as attributes wherever the function is already known. A generic connector adapter can still belong in adapter.

For example, a BME680 breakout and an environmental FeatherWing can share a sensor family. On the sensor page, show **By measurement**, **By interface** and **By format**. The latter two are links to filtered lists. They do not allocate extra pattern IDs. For a schematic comparison, the actual sensor, supply, level translation and connectors remain visible in the functional blocks.

## Sensor

| Current root | Projects |
|---|---:|
| sensor_breakout | 434 |
| sensor_shield | 9 |
| sensor_interface | 6 |
| sensor_evaluation | 2 |
| sensor | 2 |
| sensor_adapter | 1 |
| sensor_array | 1 |

The seven branches cover **455 projects**. Put them under **sensor** first. The 331 in sensor_breakout/i2c should remain one click away through an I²C filter. The seven dual-bus examples split between i2c_spi (5) and spi_i2c (2) should share one bus set. Mark the primary bus separately only when documented. A bus inside a circuit does not establish that it is exposed.

Of these 455, 426 show one distinct sensor family in the saved blocks, nine show more than one, and 20 show none. Those are discovery clues. Another 69 projects outside the seven branches have sensor blocks, often as a secondary feature. An onboard accelerometer alone should never turn a game controller into a motion sensor board.

- [PMS7003 Adapter · 2e25e9](../../../../parts/oomp_project_github_soldered_electronics_pms7003_sensor_adapter_hardware_design_sensor_pms7003_adapter_current/README.md) belongs directly in sensor. Show “external sensor adapter · UART” beside its example. Its saved blocks show a switching converter and two UART headers. Do not claim that a particulate sensor is fitted.
- [Adafruit Proximity Trinkey · abd199](../../../../parts/oomp_project_github_adafruit_adafruit_proximity_trinkey_pcb_adafruit_proximity_trinkey_current/README.md) has an APDS9960. Compare it with optical sensing boards and retain USB as its host interface.
- [HX711 Load Cell easyC · 0b3ba5](../../../../parts/oomp_project_github_soldered_electronics_load_cell_ampfilier_hx711_board_with_easy_c_hardware_design_sensor_load_cell_hx711_easyc_current/README.md) and [Spark Fun open Scale · 3bf145](../../../../parts/oomp_project_github_sparkfun_open_scale_spark_fun_open_scale_current/README.md) belong in a load-cell comparison if their signal inputs agree. The auxiliary temperature sensor on openScale should not determine its type. Keep a generic ADC separate.
- [SparkFun Magnetic Imaging Tile - 8x8 · 6e8748](../../../../parts/oomp_project_github_sparkfun_spark_fun_magnetic_imaging_tile_magnetic_imaging_tile_current/README.md) is a magnetic array candidate. Check the transducers and multiplexer before assigning the leaf.

A second pass suggests **465** sensor projects. Review the following eleven incoming candidates and one possible outgoing assignment before moving them.

| Direction | Current project | Current path |
|---|---|---|
| To input/touch | [Adafruit CAP1188 · ac2a45](../../../../parts/oomp_project_github_adafruit_adafruit_cap1188_pcb_adafruit_cap1188_current/README.md) | sensor_breakout/touch |
| Into sensor | [Adafruit HX711 ADC Breakout · 63ac24](../../../../parts/oomp_project_github_adafruit_adafruit_hx711_24_bit_adc_pcb_adafruit_hx711_adc_breakout_current/README.md) | analog/adc |
| Into sensor | [Qwiic Scale · 53c111](../../../../parts/oomp_project_github_sparkfun_qwiic_scale_qwiic_scale_current/README.md) | analog/adc |
| Into sensor | [weather bit · 489b92](../../../../parts/oomp_project_github_sparkfun_micro_bit_weather_bit_weather_bit_current/README.md) | host_shield/microbit/weather |
| Into sensor | [Spark Fun T5403 Barometer Breakout · b8811a](../../../../parts/oomp_project_github_sparkfun_spark_fun_t5403_barometric_breakout_spark_fun_t5403_barometer_breakout_current/README.md) | interface/i2c |
| Into sensor | [ZX Distance and Gesture Sensor PTH · 1b639e](../../../../parts/oomp_project_github_sparkfun_zx_distance_and_gesture_sensor_zx_distance_and_gesture_sensor_pth_current/README.md) | interface/i2c |
| Into sensor | [ZX Gesture Sensor SMD · b1b4a6](../../../../parts/oomp_project_github_sparkfun_zx_gesture_sensor_smd_zx_gesture_sensor_smd_current/README.md) | interface/i2c |
| Into sensor | [Adafruit PMSA003 I · 6609c1](../../../../parts/oomp_project_github_adafruit_adafruit_pmsa003_i_pcb_adafruit_pmsa003_i_current/README.md) | mixed/i2c |
| Into sensor | [ADXL362 Wake On Shake · fd0a22](../../../../parts/oomp_project_github_sparkfun_wake_on_shake_adxl362_wake_on_shake_current/README.md) | motion_switch |
| Into sensor | [SparkFun Power Meter - ACS37800 (Qwiic) · a706c6](../../../../parts/oomp_project_github_sparkfun_x_qwiic_power_meter_acs37800_qwiic_power_meter_acs37800_current/README.md) | power_meter/i2c |
| Into sensor | [Geiger Counter · 510018](../../../../parts/oomp_project_github_sparkfun_geiger_counter_geiger_counter_current/README.md) | radiation_counter |
| Into sensor | [Capacitive Soil Moisture Sensor CY8CMBR3102 · 4dc7a7](../../../../parts/oomp_project_github_sparkfun_spark_fun_capacitive_soil_moisture_sensor_cy8_cmbr3102_capacitive_soil_moisture_cy8cmbr3102_current/README.md) | touch_input/i2c |

Group sensor children by measurement. Environmental, optical, motion, gas, magnetic, current, temperature and load cell make useful starting points. Use an explicit combination only for recurring multisensor designs. Keep rarer examples at sensor until a useful comparison exists. The CSV's suggested paths are provisional, sometimes only a parent. Saved block labels such as thermocouple can be nested under temperature after checking the circuit.

## Display and lighting

Use **display/e_paper** for E Ink, eink, e-ink, epaper and e-paper searches. Match the display technology once in both the pattern and block dictionaries. Keep the original panel name and controller part in the example. The functional blocks split 14 display/eink and one display/e_paper across these 15 boards. Compare fitted panel, external-panel adapter and complete controller separately within the family.

| Current pattern | Boards | Examples |
|---|---:|---|
| display/e_paper | 1 | [Adafruit Mag Tag 2.9in · f32d71](../../../../parts/oomp_project_github_adafruit_adafruit_mag_tag_pcbs_adafruit_mag_tag_2_9in_current/README.md) |
| display_breakout/spi | 8 | [Adafruit 1.54in e Ink Breakout · 0ab7f0](../../../../parts/oomp_project_github_adafruit_adafruit_e_paper_display_breakout_pcbs_adafruit_1_54in_e_ink_breakout_current/README.md) · [Adafruit 1.54in e Ink Breakout with EYESPI · 4b0ba4](../../../../parts/oomp_project_github_adafruit_adafruit_e_paper_display_breakout_pcbs_adafruit_1_54in_e_ink_breakout_with_eyespi_current/README.md) · [Adafruit 2.13in Tri Color e Ink Display · 184dd4](../../../../parts/oomp_project_github_adafruit_adafruit_e_paper_display_breakout_pcbs_adafruit_2_13in_tri_color_e_ink_display_current/README.md) · [Adafruit 2.13in Tri Color e Ink with EYESPI · 6e5095](../../../../parts/oomp_project_github_adafruit_adafruit_e_paper_display_breakout_pcbs_adafruit_2_13in_tri_color_e_ink_with_eyespi_current/README.md) · [Adafruit 2.7in Tri Color e Ink Display · 5c5bfd](../../../../parts/oomp_project_github_adafruit_adafruit_e_paper_display_breakout_pcbs_adafruit_2_7in_tri_color_e_ink_display_current/README.md) · [Adafruit 2.7in Tri Color e Ink Display with EYESPI · 2b5c6e](../../../../parts/oomp_project_github_adafruit_adafruit_e_paper_display_breakout_pcbs_adafruit_2_7in_tri_color_e_ink_display_with_eyespi_current/README.md) · [Adafruit 2.9in e Ink Display · 2cd28a](../../../../parts/oomp_project_github_adafruit_adafruit_e_paper_display_breakout_pcbs_adafruit_2_9in_e_ink_display_current/README.md) · [Adafruit e Ink Breakout Friend · b95aa8](../../../../parts/oomp_project_github_adafruit_adafruit_e_paper_display_breakout_pcbs_adafruit_e_ink_breakout_friend_current/README.md) |
| display_shield/spi | 4 | [Adafruit 2.13in Tri Color e Ink Feather Wing · 322084](../../../../parts/oomp_project_github_adafruit_adafruit_e_paper_display_breakout_pcbs_adafruit_2_13in_tri_color_e_ink_feather_wing_current/README.md) · [Adafruit 2.13in e Ink Bonnet · 480f35](../../../../parts/oomp_project_github_adafruit_adafruit_2_13in_e_ink_bonnet_pcb_adafruit_2_13in_e_ink_bonnet_current/README.md) · [Adafruit 2.9in e Ink Feather Wing · 301115](../../../../parts/oomp_project_github_adafruit_adafruit_e_paper_display_breakout_pcbs_adafruit_2_9in_e_ink_feather_wing_current/README.md) · [Adafruit E Ink Bonnet for Raspberry Pi · 0b993b](../../../../parts/oomp_project_github_adafruit_adafruit_e_ink_bonnet_for_raspberry_pi_pcb_adafruit_e_ink_bonnet_for_raspberry_pi_current/README.md) |
| host_shield/circuit_playground/eink | 1 | [Circuit Playground Tri color E Ink Gizmo · e11881](../../../../parts/oomp_project_github_adafruit_adafruit_circuit_playground_tri_color_e_ink_gizmo_pcb_circuit_playground_tri_color_e_ink_gizmo_current/README.md) |
| host_shield/feather/eink | 1 | [Adafruit e Ink Feather Friend · 7ed2bc](../../../../parts/oomp_project_github_adafruit_adafruit_e_paper_display_breakout_pcbs_adafruit_e_ink_feather_friend_current/README.md) |

For **lighting/addressable_led**, combine lighting/addressable (8), lighting/addressable_led (15) and lighting_shield/addressable (1). Another 19 lighting projects contain an addressable block. Start with [Spark Funws2812b Breakout · 9cb623](../../../../parts/oomp_project_github_sparkfun_ws2812_breakout_spark_funws2812b_breakout_current/README.md), currently stranded at lighting. A pixel used for status on a controller or level shifter is insufficient. Preserve data protocol, pixel count, matrix or ring geometry, and the distinction between a driver and a populated array.

## Other overlapping names

Counts below describe selected existing groups. They overlap and should not be added to the family totals.

| Current overlap | Suggested treatment |
|---|---|
| analog_converter, data_conversion, data_converter, analog/adc, analog/dac (25) | Use analog/adc, analog/dac or a combined converter. The MCP4725 appears across three labels. Keep sensor-specific front ends discoverable by application. |
| usb_uart (12) and interface/usb_uart (11) | Use interface/usb_uart. Keep a multiplexer as an option. A USB hub, host or isolator is a different function. |
| clock/realtime (9), realtime_clock/i2c (5), clock/i2c (1) | Use clock/realtime for the 15 RTC candidates. Separate a complete clock with a dedicated display from a timekeeping module. |
| interface/level_translation (8) and level_translation (2) | Use interface/level_translation. Keep bus direction and supply ranges. |
| io_expander/i2c (1) and interface/io_expander/i2c (2) | Use interface/io_expander. Also review the 19 generic interface/i2c entries for expanders, sensors, muxes and level translators. |
| relay, relay_controller and drive/relay (6) | Use drive/relay. Preserve solid-state, latching, mechanical and channel details. Check generic driver boards for others. |
| gps_shield, gnss_receiver, communication/gnss, radio/gps, shield/gnss, gnss | Use gnss as the parent. GPS is a search term and constellation detail. Keep correction, timing, tracker and receiver functions distinct. |
| controller/robot and controller/robotics (4), shield/robotics (5) | Use controller/robotics. Record host and onboard processing separately. |
| audio/player and audio/playback (4) | Use audio/player. Keep recording and decoding distinct. |
| programming, programmer and programming_adapter (13) | Use programming with distinct active programmer and passive pin adapter roles. |
| security, security_module, security_shield (7) and shield/security (1) | Use security. Retain coprocessor versus TPM and bus details. |
| mcu_breakout and mcu_module (201) | Use mcu. Organize by processor family. Arduino, Feather, wireless and USB should not compete with AVR or ESP32 at the same level. |

**Avoid blanket aliases.** Segment can mean a bar graph or alphanumeric display, so it is broader than seven_segment. A passive I²C hub and an addressed bus multiplexer behave differently. NFC tags and RFID readers should remain distinguishable. A motor driver and its motor-control MCU are different comparison targets. Treat power measurement as sensing and power conversion as power.

## Proposed first level

One provisional destination per board. Counts include individual moves for review. The final column lists current first-level sources with their contributions.

| Family | Projects | Primary job | Current sources |
|---|---:|---|---|
| **sensor** | 465 | Measure a physical quantity or connect a dedicated transducer. | sensor_breakout (433), sensor_shield (9), sensor_interface (6), interface (3), sensor_evaluation (2), analog (2), sensor (2), touch_input (1), mixed (1), host_shield (1), motion_switch (1), radiation_counter (1), sensor_adapter (1), power_meter (1), sensor_array (1) |
| **mcu** | 204 | Expose a programmable MCU or processor module for general use. | mcu_breakout (197), mcu_module (4), wearable (3) |
| **display** | 161 | Show information or drive a panel. | display_breakout (85), display_shield (31), display (17), display_controller (8), host_shield (7), display_driver (5), interface (4), display_adapter (3), shield (1) |
| **interface** | 135 | Bridge, translate, isolate or expand a wired connection. | interface (87), usb_uart (12), interface_shield (8), i2c_hub (6), usb_bridge (6), usb_hub (3), level_translation (2), can_bus (2), remote_control (2), io_expander (1), usb_switch (1), usb_host (1), usb_isolator (1), ethernet (1), usb_interface (1), shield (1) |
| **adapter** | 133 | Adapt connectors or carry a module without a more specific primary purpose. | passive_adapter (108), carrier (15), adapter (7), host_adapter (3) |
| **power** | 95 | Supply, store, distribute, switch or protect power. | battery (44), power_converter (38), power_switch (4), shield (2), protection (1), power_distribution (1), drive (1), power_shield (1), battery_shield (1), power (1), mixed (1) |
| **input** | 88 | Accept a deliberate user action. | input (73), touch_shield (4), touch_input (2), input_controller (2), touch_controller (2), keyboard (1), mixed (1), host_adapter (1), game_controller (1), sensor_breakout (1) |
| **radio** | 84 | Exchange wireless signals, including identification tags. | radio (47), radio_shield (12), interface (9), shield (8), rfid (2), host_shield (2), antenna (1), communication (1), radio_gateway (1), rfid_reader (1) |
| **lighting** | 81 | Emit light or control illumination. | lighting (65), lighting_controller (9), lighting_shield (3), wearable (2), mixed (1), host_shield (1) |
| **audio** | 78 | Capture, process or reproduce sound. | audio (71), audio_shield (6), wearable (1) |
| **drive** | 63 | Operate motors, relays, servos and other loads. | driver (39), drive (7), motor_shield (5), motor_driver (3), relay_controller (2), servo_controller (2), servo_shield (2), driver_shield (2), relay (1) |
| **gnss** | 58 | Determine position, provide corrections or recover satellite time. | gnss (44), gps_shield (6), radio (5), gnss_receiver (1), shield (1), communication (1) |
| **controller** | 36 | Run a specific application, such as robotics or a game. | controller (29), shield (5), wearable (2) |
| **analog** | 35 | Convert or condition a general-purpose signal. | analog (14), analog_converter (9), data_converter (4), analog_switch (3), analog_multiplexer (2), voltage_reference (1), signal_generator (1), data_conversion (1) |
| **clock** | 24 | Keep time or generate timing signals. | clock (13), realtime_clock (7), clock_generator (2), timer (1), oscillator (1) |
| **prototyping** | 21 | Provide a construction or experimental area. | prototyping (12), prototype_shield (8), host_adapter (1) |
| **data_logger** | 17 | Capture and record observations. | data_logger (14), host_shield (1), memory (1), shield (1) |
| **storage** | 14 | Store data or connect removable media. | memory (12), storage_shield (2) |
| **non_electrical** | 14 | Retain identified mechanical and artwork examples. | non_electrical (14) |
| **programming** | 13 | Program or debug a target. | programmer (11), programming_adapter (1), programming (1) |
| **security** | 8 | Provide a hardware security or authentication function. | security_module (3), security (3), security_shield (1), shield (1) |
| **logic** | 5 | Perform a digital logic or shift operation. | logic (3), shift_register (2) |
| **test** | 4 | Test a device or supply a known test condition. | test (2), resistance_box (1), controller (1) |
| **imaging** | 2 | Capture an image or provide a dedicated camera interface. | host_shield (1), camera (1) |

**1,838 provisional assignments + 45 held = 1,883 projects.** The hold list contains 35 PCB-only and three other unclassified projects, plus seven ambiguous mixed or shield projects. Filter proposed_family for Review in boards.csv. This is a review queue, not a new public part.

## Four paths that need a board-by-board split

Most current paths have just one suggested first-level destination. Four paths span multiple proposed families. These 34 projects need individual routing even for a first-level migration.

| Current path | Boards | Decision |
|---|---:|---|
| interface/i2c | 19 | Check the T5403 and two ZX gesture boards for sensing. Keep general bus tools under interface. |
| analog/adc | 7 | Check the HX711 and Qwiic Scale for dedicated load-cell use. Keep general ADCs under analog. |
| host_adapter/raspberry_pi | 2 | Compare the Perma Proto construction area with the Keybow input board. |
| mixed | 6 | Check the LED, bumper and ideal diode by function. Hold the other three for review. |

## Migration order and checks

1. Normalize spelling and search aliases first. Test all 15 e-paper examples and the seven mixed I²C/SPI sensor examples. Verify the 24 existing addressable-light examples and inspect the 19 extra candidates. Apply the same vocabulary to the functional block search.
2. Pilot sensor and display with example tables in Markdown. Keep a single primary pattern per project. Index other confirmed capabilities as filters. In this snapshot, 146 boards have shield somewhere in the pattern path across 21 roots. Remove that level only once the equivalent format link works.
3. Review conflicts before expanding. [Adafruit ADS1115 ADC STEMMA QT · 5e1955](../../../../parts/oomp_project_github_adafruit_ads1_x15_breakout_board_pcbs_adafruit_ads1115_adc_stemma_qt_current/README.md) has an ADS1115 title and an ADS1015 block. [Adafruit BMP390 · 78ac17](../../../../parts/oomp_project_github_adafruit_adafruit_bmp3xx_pcb_adafruit_bmp390_current/README.md) has a BMP390 title and a BMP388 block. [Adafruit Neo Matrix 8x8 SK6812 · 276bef](../../../../parts/oomp_project_github_adafruit_adafruit_neo_pixel_8x8_matrix_adafruit_neo_matrix_8x8_sk6812_current/README.md) names SK6812 while its block says WS2812B. A shared family may be justified. Do not change device matches from these labels.
4. Preserve old pattern IDs and numbered example addresses in a lookup keyed by old pattern and board ID. Reserve existing numbers before allocating new ones. Keep the original harvested records. Regenerate navigation, parts, example links, board diagrams, reports and MCP results together. Test old links, all distinct project IDs, no collisions and a second unchanged build.

## Audit scope

The [published circuit index](../../squares/index.js), [project inventory](../../harvest/catalogue/reconciliation/boards.csv) and [category index](../../../board_atlas/categories.json) agree on all 1,883 project IDs. Each of the 1,883 distinct pattern example READMEs contains its project ID. The [navigation tree](../../../../navigation/board_pattern/README.md) matches all 555 expected nodes including the root. Of the 472 paths with direct assignments, 251 have a single direct example. 34 top-level branches have only one project. Small numbers alone are not a reason to merge distinct functions.

This is a structural audit of published labels, titles and saved block membership. It did not retrace schematics, verify every target part or rerun matching. Proposed second-level paths require review. The [number registry](../../../../config/functional_blocks/pattern_example_numbers.json) and live navigation are untouched.
