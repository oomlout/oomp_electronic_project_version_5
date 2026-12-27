<!-- oomp:reference:start -->
# Adafruit ADS122 C04 24 Bit ADC

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_ads122_c04_24_bit_adc_pcb_adafruit_ads122_c04_24_bit_adc_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_ads122_c04_24_bit_adc_pcb_adafruit_ads122_c04_24_bit_adc_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `786febc42707b3c1d1763af5a28d6b4271c8deb0a45155105b5aeab59d5a1e9e`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_analog_converter_i2c_adafruit` · proposed · machine · 73 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_ads122_c04_24_bit_adc_pcb_adafruit_ads122_c04_24_bit_adc_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B1) | I²C and control | SCL and SDA share the row with DRDY and RESET. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B8) | ADC and reference | AIN0–3 and REF_P/N reach IC1. |
<!-- catalogue-blocks:end -->
