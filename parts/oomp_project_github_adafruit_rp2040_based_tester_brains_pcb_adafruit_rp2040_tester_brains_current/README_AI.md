<!-- oomp:reference:start -->
# Adafruit RP2040 Tester Brains

[Definition](../../config/part_details/oomp_project_github_adafruit_rp2040_based_tester_brains_pcb_adafruit_rp2040_tester_brains_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_rp2040_based_tester_brains_pcb_adafruit_rp2040_tester_brains_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `21bfc30ebae11d56598c25ef31c0ce8e8115caa187b8abb596a4b321b6f654d2`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_programmer_test_fixture_adafruit` · proposed · machine · 280 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_rp2040_based_tester_brains_pcb_adafruit_rp2040_tester_brains_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP8](oomp_normalized/presentation/functional_blocks.html#B6) | I2C, UART and SWD | Use the serial pairs or SWCLK, SWDIO and target reset. GPIO28, VMEAS and the supply contacts share this header. |
<!-- catalogue-blocks:end -->
