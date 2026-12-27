<!-- oomp:reference:start -->
# Adafruit FONA 800 GSM Breakout

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_fona_800_gsm_breakout_pcb_adafruit_fona_800_gsm_breakout_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_fona_800_gsm_breakout_pcb_adafruit_fona_800_gsm_breakout_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `c08983e5175e3f14daf2c968bdbb9ca89d1d7e42b21f45713bd5d6d148b82d57`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_interface_cellular_adafruit` · partial · machine · 248 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm U1 SIM800H versus SIM800L before selecting the assembled module.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_fona_800_gsm_breakout_pcb_adafruit_fona_800_gsm_breakout_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP3](oomp_normalized/presentation/functional_blocks.html#B25) | Buzzer output | VBAT and the Q1 switched return with D3 across the pair. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B26) | Microphone pair | MIC2+ and MIC2- connect directly to U1. The jack uses MIC1+. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B27) | Cellular control | TXD, RI and status use IC1. RXD uses D4. Speaker pair 2 reaches U1. VBAT and VCCIO are separate. |
| [ADC0](oomp_normalized/presentation/functional_blocks.html#B28) | ADC access | ADC goes directly to U1. |
| [PWM0](oomp_normalized/presentation/functional_blocks.html#B29) | Buzzer control | PWM from U1 also drives Q1. |
| [VBUS0](oomp_normalized/presentation/functional_blocks.html#B30) | USB supply | +5V shares X2 and the charger input. U1 VBUS uses a separate net. |
<!-- catalogue-blocks:end -->
