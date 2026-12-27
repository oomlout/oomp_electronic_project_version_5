<!-- oomp:reference:start -->
# floppy featherwing

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_floppy_pcb_floppy_featherwing_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_floppy_pcb_floppy_featherwing_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `09bf602342b32bac7676edde51975051c1a61c0a63f004e4af0d28138091ccbd`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_passive_adapter_floppy_adafruit` · proposed · machine · 94 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_floppy_pcb_floppy_featherwing_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B2) | Disk signals | CHANGE, SIDE, READDATA, PROT, TRACK0, WRITEGATE and WRITEDATA share FDD1. I²C passes through. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B3) | Disk controls | A0 to A5 carry DENSITY, INDEX, SELECT, ENABLE, DIRECTION and STEP. SPI and UART pass through. |
| [MS1](oomp_normalized/presentation/functional_blocks.html#B4) | Feather host | Host GPIO and analog rows carry floppy signals. SPI, I²C and serial contacts pass to JP1 and JP3. |
| [FDD1](oomp_normalized/presentation/functional_blocks.html#B5) | Disk IDC | Read, write and control run directly to MS1. READY uses CHANGE. R1 biases READDATA. |
<!-- catalogue-blocks:end -->
