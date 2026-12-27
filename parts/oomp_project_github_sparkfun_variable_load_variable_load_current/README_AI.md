<!-- oomp:reference:start -->
# Variable Load

[Definition](../../config/part_details/oomp_project_github_sparkfun_variable_load_variable_load_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_variable_load_variable_load_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `e3a014f9f1ca8e06a68e1b24d86053038d5e6858ceaa6266152f3bd696374b50`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_power_electronic_load_sparkfun` · proposed · machine · 189 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_variable_load_variable_load_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J6](oomp_normalized/presentation/functional_blocks.html#B22) | 5V contacts | 5V to U1. GND to U1. |
| [J7](oomp_normalized/presentation/functional_blocks.html#B23) | Serial and supply | 5V to U1. GND to U1. RXI to U1. TXO to U1. |
| [J2](oomp_normalized/presentation/functional_blocks.html#B24) | LCD row | LCD_D4 to LCD_D7 plus E, RS and RW reach U1. CONTRAST is separate. |
| [J5](oomp_normalized/presentation/functional_blocks.html#B25) | SWD debug | SWDCK, SWDIO and XRES reach U1. Check the 5V pad separately from logic levels. |
<!-- catalogue-blocks:end -->
