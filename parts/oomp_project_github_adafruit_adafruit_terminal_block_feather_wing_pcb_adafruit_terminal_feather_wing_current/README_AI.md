<!-- oomp:reference:start -->
# Adafruit Terminal Feather Wing

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_terminal_block_feather_wing_pcb_adafruit_terminal_feather_wing_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_terminal_block_feather_wing_pcb_adafruit_terminal_feather_wing_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `d6167891e9888418efd54344cd1d5ebeb943b506797aca95bad4618b42661898`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_adapter_terminal_adafruit` · proposed · machine · 93 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_terminal_block_feather_wing_pcb_adafruit_terminal_feather_wing_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [MS1](oomp_normalized/presentation/functional_blocks.html#B1) | Feather terminal adapter | Feather pins fan out to terminal groups including SCL and SDA. S2 can ground ENABLE. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B2) | Feather bus row | SCL/SDA share this row with USB, VBAT, enable and GPIO fanout. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B3) | Feather signal row | SCK, MOSI, MISO, RX, TX and GPIO contacts pass through from MS1. |
<!-- catalogue-blocks:end -->
