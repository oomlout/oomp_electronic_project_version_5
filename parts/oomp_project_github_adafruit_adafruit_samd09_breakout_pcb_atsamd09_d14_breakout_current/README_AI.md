<!-- oomp:reference:start -->
# ATSAMD09 D14 Breakout

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_samd09_breakout_pcb_atsamd09_d14_breakout_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_samd09_breakout_pcb_atsamd09_d14_breakout_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `8b17de79523265f544e4196abad5236a226391dbf78005e320128ce81b44ab37`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_samd_adafruit` · proposed · machine · 78 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_samd09_breakout_pcb_atsamd09_d14_breakout_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B7) | SWD debug | Connect a debugger to clock and data · Exposes +5V, 3.3V, GND, PA16, PA17, PA22, PA23 and more · connects to IC1 ATSAMD09D14A-MU / SW1 KMR2 |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B8) | Digital I/O | Connect external digital inputs or outputs · Exposes PA02, PA03, PA04, PA05, PA06, PA07, PA08 and more · connects to IC1 ATSAMD09D14A-MU |
<!-- catalogue-blocks:end -->
