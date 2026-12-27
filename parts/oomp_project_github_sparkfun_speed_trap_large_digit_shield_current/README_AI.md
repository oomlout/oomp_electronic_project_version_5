<!-- oomp:reference:start -->
# Large Digit Shield

[Definition](../../config/part_details/oomp_project_github_sparkfun_speed_trap_large_digit_shield_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_speed_trap_large_digit_shield_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `99ba2cba350b5969cd0f6daee465c69afdcf441a0bedd3eddb5fa0f5df82b9ba`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_passive_adapter_display_sparkfun` · proposed · machine · 45 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_speed_trap_large_digit_shield_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B1) | Digit signals | Pins 2 to 4 carry CLOCK, ENABLE and SER_OUT. J2 provides 12V and shares 5V and GND. |
| [J1](oomp_normalized/presentation/functional_blocks.html#B2) | Display host | D5, D6 and D7 reach JP2. SCL and SDA pass to the LIDAR socket JP1. |
<!-- catalogue-blocks:end -->
