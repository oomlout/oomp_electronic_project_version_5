<!-- oomp:reference:start -->
# Adafruit Py Ruler

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_py_ruler_pcb_adafruit_py_ruler_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_py_ruler_pcb_adafruit_py_ruler_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `95b58d2a1d1c754aba22737a2ed6cf4f1572bf375a3cec0d7faac4a5dbe34b48`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_samd_adafruit` · proposed · machine · 109 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_py_ruler_pcb_adafruit_py_ruler_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP3](oomp_normalized/presentation/functional_blocks.html#B11) | Serial, reset and battery | RXD and TXD share pins with SCK and MOSI, D3/A3 and D4/A2. Reset, VBAT and ground complete this row. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B12) | I2C and analog access | SDA and SCL share D0/A4 and D2/A1. D2 also carries MISO. D1/A0, 3.3V and VBUS complete this row. |
<!-- catalogue-blocks:end -->
