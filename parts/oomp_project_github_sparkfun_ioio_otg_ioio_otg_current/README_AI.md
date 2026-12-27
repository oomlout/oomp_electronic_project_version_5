<!-- oomp:reference:start -->
# IOIO OTG

[Definition](../../config/part_details/oomp_project_github_sparkfun_ioio_otg_ioio_otg_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_ioio_otg_ioio_otg_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `6be3c90d579241597aadc4d3ce538a742fce47492ef38549e2bd28bbfefd8356`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_pic24_sparkfun` · proposed · machine · 234 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_ioio_otg_ioio_otg_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP14](oomp_normalized/presentation/functional_blocks.html#B19) | Boot strap | BOOT to U1. |
| [JP15](oomp_normalized/presentation/functional_blocks.html#B20) | P7 access | P7 to R1. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B21) | Ground contacts | GND to U1. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B22) | VIN contacts | VIN to U2. |
| [JP17](oomp_normalized/presentation/functional_blocks.html#B23) | Ground contacts | GND to U1. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B24) | Regulated rail | 3.3V to U1. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B25) | Regulated rail | 5V to U2. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B26) | Ground contacts | GND to U1. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B27) | Ground contacts | GND to U1. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B28) | PIC24 I/O | PIN20 to 30 fan out from U1. No bus assignment inferred. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B29) | PIC24 I/O | PIN31 to 46 fan out from U1. No bus assignment inferred. |
| [JP20](oomp_normalized/presentation/functional_blocks.html#B30) | PIC24 I/O | PIN1 to 19 fan out from U1. No bus assignment inferred. |
<!-- catalogue-blocks:end -->
