<!-- oomp:reference:start -->
# Spark Fun Teensy Adapter

[Definition](../../config/part_details/oomp_project_github_sparkfun_teensy_arduino_shield_adapter_spark_fun_teensy_adapter_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_teensy_arduino_shield_adapter_spark_fun_teensy_adapter_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `9a917f98c608221204fc321a99ccdc2ddf86f2ce6ff2b893613beb1ce39a5665`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_passive_adapter_teensy_sparkfun` · proposed · machine · 104 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_teensy_arduino_shield_adapter_spark_fun_teensy_adapter_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B6) | Teensy I/O | AREF and ground reach JP11. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B7) | Teensy I/O | A8 and A9 reach JP11. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B8) | Teensy I/O | A10 and A11 reach JP11. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B9) | Teensy I/O | A14/DAC and PROG reach JP11. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B10) | Arduino bus | SPI and RX/TX pass between hosts. Check SDA/SCL jumpers. Analog and GPIO contacts fan out. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B11) | ISP header | MISO, MOSI, SCK and RESET share the host. Check JP4 before powering. |
| [JP11](oomp_normalized/presentation/functional_blocks.html#B12) | Teensy bus | SPI and RX/TX pass between hosts. Check SDA/SCL jumpers. Analog and GPIO contacts fan out. |
<!-- catalogue-blocks:end -->
