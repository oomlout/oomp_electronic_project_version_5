<!-- oomp:reference:start -->
# MM Mikro BUS Carrier

[Definition](../../config/part_details/oomp_project_github_sparkfun_micro_mod_mikro_bus_carrier_board_mm_mikro_bus_carrier_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_micro_mod_mikro_bus_carrier_board_mm_mikro_bus_carrier_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `9d218f19733585292ca3849802ceaf54a0d8e1808f58fa2a7b7279cc981d53aa`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_carrier_micromod_sparkfun` · proposed · machine · 199 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_micro_mod_mikro_bus_carrier_board_mm_mikro_bus_carrier_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J4](oomp_normalized/presentation/functional_blocks.html#B17) | Battery rail | V_BATT and ground reach the charger branch. |
| [J6](oomp_normalized/presentation/functional_blocks.html#B18) | SPI and control | COPI, CIPO, SCK and CS share MIK_RST, MIK_INT and I2C_INT. |
| [J7](oomp_normalized/presentation/functional_blocks.html#B20) | mikroBUS peripheral I/O | SCL, SDA, SPI, RX and TX accompany AN, PWM, interrupt, reset and power. |
| [J9](oomp_normalized/presentation/functional_blocks.html#B26) | SWD debug | SWDCK and SWDIO are paired with reset, 3.3 V and ground. |
<!-- catalogue-blocks:end -->
