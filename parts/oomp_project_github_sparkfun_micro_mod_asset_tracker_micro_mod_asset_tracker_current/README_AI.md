<!-- oomp:reference:start -->
# Micro Mod Asset Tracker

[Definition](../../config/part_details/oomp_project_github_sparkfun_micro_mod_asset_tracker_micro_mod_asset_tracker_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_micro_mod_asset_tracker_micro_mod_asset_tracker_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `b2050a18101914df879bda92417627d6d6cbece826e53c0a6145c8b33350ed5c`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_radio_cellular_sparkfun` · proposed · machine · 686 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_micro_mod_asset_tracker_micro_mod_asset_tracker_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J12](oomp_normalized/presentation/functional_blocks.html#B3) | Host I2C | I2C_SCL and I2C_SDA share J4 and J7. Check pull-ups before attaching a device. |
| [J9](oomp_normalized/presentation/functional_blocks.html#B114) | Reset tap | Reset reaches J4 and the SWD row. |
| [J16](oomp_normalized/presentation/functional_blocks.html#B115) | Battery access | V_BATT and GND join J15 and the charge circuit. |
| [J10](oomp_normalized/presentation/functional_blocks.html#B116) | Return row | All six contacts join the processor ground. |
| [J8](oomp_normalized/presentation/functional_blocks.html#B117) | Processor breakout | A0, A1, D0, D1, PWM0 and PWM1 reach J4. D0 also appears on J5. |
| [J6](oomp_normalized/presentation/functional_blocks.html#B118) | Logic rails | 1.8V, 3.3V, VCCIO and VIN are distinct contacts. Verify translation at IC1 to IC3. |
| [J14](oomp_normalized/presentation/functional_blocks.html#B119) | Modem I2C | SARA_SCL and SARA_SDA reach U7 before the modem 1.8V side. Check VCCIO. |
| [J19](oomp_normalized/presentation/functional_blocks.html#B120) | Drain access | Net-(Q3-D) to Q3. |
| [J5](oomp_normalized/presentation/functional_blocks.html#B121) | Shared SPI | SCK, SDI and SDO join J4 and J11. D0 and ground accompany the bus. Check card selection. |
| [J13](oomp_normalized/presentation/functional_blocks.html#B122) | Drain access | Net-(Q1-D) to Q1. |
| [J2](oomp_normalized/presentation/functional_blocks.html#B123) | SWD debug | SWDCK and SWDIO reach the processor socket J4 alongside reset, 3.3V and ground. |
| [J18](oomp_normalized/presentation/functional_blocks.html#B124) | Modem USB | SARA_USB_D+ and SARA_USB_D- reach U1 with VUSB_DET and ground. Verify detect bias. |
<!-- catalogue-blocks:end -->
