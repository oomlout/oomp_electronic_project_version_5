<!-- oomp:reference:start -->
# Adafruit TLV320 DAC3100 I2 S DAC

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_tlv320_dac3100_i2_s_dac_pcb_adafruit_tlv320_dac3100_i2_s_dac_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_tlv320_dac3100_i2_s_dac_pcb_adafruit_tlv320_dac3100_i2_s_dac_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `ee3b5f20cf24e0705e39fce3c942b9197cffbff64105708f785a312a138acb4e`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_audio_adafruit` · proposed · machine · 104 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_tlv320_dac3100_i2_s_dac_pcb_adafruit_tlv320_dac3100_i2_s_dac_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP3](oomp_normalized/presentation/functional_blocks.html#B7) | DAC bus and speaker | SPKM/SPKP reach X1. SCL and SDA pull to 3.3V. DATA_IN, WORDSEL_IN, BITCLK_IN and MCLK reach U1. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B8) | Analog audio and reset | MIC has a copper link to MICDET at SJ1. MICBIAS via R3. AIN1/2, GPIO1, reset and coupled OUTR/L. |
<!-- catalogue-blocks:end -->
