<!-- oomp:reference:start -->
# Adafruit FONA SIM5320 3 G Breakout

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_fona_simcom_3_g_breakout_pcb_adafruit_fona_sim5320_3_g_breakout_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_fona_simcom_3_g_breakout_pcb_adafruit_fona_sim5320_3_g_breakout_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `2334ac356a1001759dda114909b369a10674d348b2b18631181411491e00dd81`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_interface_cellular_adafruit` · proposed · machine · 254 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_fona_simcom_3_g_breakout_pcb_adafruit_fona_sim5320_3_g_breakout_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B29) | Cellular control | TXD, RI and status use IC1. RXD uses D4. RTS uses Q2. The microphone and speaker pairs reach U1. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B30) | Modem bus | I2C_SCL and I2C_SDA reach U1 directly. Check pull-ups and logic levels externally. |
<!-- catalogue-blocks:end -->
