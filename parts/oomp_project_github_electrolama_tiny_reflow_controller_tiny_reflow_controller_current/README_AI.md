<!-- oomp:reference:start -->
# Tiny Reflow Controller

[Definition](../../config/part_details/oomp_project_github_electrolama_tiny_reflow_controller_tiny_reflow_controller_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_electrolama_tiny_reflow_controller_tiny_reflow_controller_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `8a5a06fb1fd36537e952b9c2b9ab65f1530040f2f1468b45d9e40baf21d0dbeb`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_controller_reflow_electrolama` · partial · machine · 186 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm SW1 and SW2 fit. Both have IT-1109S values on IT-1102W footprints.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_electrolama_tiny_reflow_controller_tiny_reflow_controller_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J6](oomp_normalized/presentation/functional_blocks.html#B27) | USB power | GND to U1. VUSB to F1. |
| [J7](oomp_normalized/presentation/functional_blocks.html#B28) | Reset | /RST to U1. GND to U1. |
| [J8](oomp_normalized/presentation/functional_blocks.html#B29) | Digital inputs | /D3 to U1. GND to U1. |
| [J9](oomp_normalized/presentation/functional_blocks.html#B30) | Digital inputs | /D2 to U1. GND to U1. |
| [J10](oomp_normalized/presentation/functional_blocks.html#B31) | I2C and power | /SCL to U1. /SDA to U1. 3V3 to U1. GND to U1. |
| [J4](oomp_normalized/presentation/functional_blocks.html#B32) | AVR programming | D11, D12 and D13 share U3 and the AVR programmer. Check RST, 3V3 and GND. |
<!-- catalogue-blocks:end -->
