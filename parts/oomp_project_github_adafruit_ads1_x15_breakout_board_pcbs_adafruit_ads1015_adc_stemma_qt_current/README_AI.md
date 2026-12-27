<!-- oomp:reference:start -->
# Adafruit ADS1015 ADC STEMMA QT

[Definition](../../config/part_details/oomp_project_github_adafruit_ads1_x15_breakout_board_pcbs_adafruit_ads1015_adc_stemma_qt_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_ads1_x15_breakout_board_pcbs_adafruit_ads1015_adc_stemma_qt_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `29e1c361c77371dd92a77cdc3474c242d8023a9007e805e808fba9b378a12a95`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_analog_adc_adafruit` · proposed · machine · 60 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_ads1_x15_breakout_board_pcbs_adafruit_ads1015_adc_stemma_qt_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B2) | ADC control | SCL and SDA reach U1. Pins 5 and 6 are ADDR and ALERT. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B6) | ADC inputs | AIN0 through AIN3 use pins 5 down to 2 between AVDD and AGND. |
<!-- catalogue-blocks:end -->
