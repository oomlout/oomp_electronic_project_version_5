<!-- oomp:reference:start -->
# Qwiic Twist

[Definition](../../config/part_details/oomp_project_github_sparkfun_qwiic_twist_qwiic_twist_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_qwiic_twist_qwiic_twist_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `3749d4b6c426f523f2f82508e83bfe94d4f39bf3a2e3329b5f83ae443d154401`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_input_controller_i2c_sparkfun` · proposed · machine · 85 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_qwiic_twist_qwiic_twist_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J3](oomp_normalized/presentation/functional_blocks.html#B3) | I²C access | Connect a controller to the clock and data pair · Exposes 3.3V, GND, SCL, SDA · connects to J2 QWIIC_CONNECTORJS-1MM / J4 QWIIC_CONNECTORJS-1MM |
| [J10](oomp_normalized/presentation/functional_blocks.html#B8) | Control and status | Use the control or status pins · Exposes ~{RST} · connects to J7 ISP / R8 10k |
| [J5](oomp_normalized/presentation/functional_blocks.html#B9) | Control and status | Use the control or status pins · Exposes ~{INT} · connects to U4 ATTINY84-ARDUINO |
<!-- catalogue-blocks:end -->
