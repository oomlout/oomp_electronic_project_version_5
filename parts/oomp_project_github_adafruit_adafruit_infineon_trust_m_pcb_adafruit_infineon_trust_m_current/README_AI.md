<!-- oomp:reference:start -->
# Adafruit Infineon Trust M

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_infineon_trust_m_pcb_adafruit_infineon_trust_m_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_infineon_trust_m_pcb_adafruit_infineon_trust_m_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `132baf27da312c821e68f3bd55e9d70269db1354cf6dc1c851cf7315d4f6086f`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_security_i2c_adafruit` · partial · machine · 42 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Trust M project versus OPTIGA_TRUST_X device. Verify fitted variant against the source BOM and exact device pinout.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_infineon_trust_m_pcb_adafruit_infineon_trust_m_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B2) | Security bus | SCL and SDA reach IC1 and QT. Pin 5 reaches IC1 RST. |
<!-- catalogue-blocks:end -->
