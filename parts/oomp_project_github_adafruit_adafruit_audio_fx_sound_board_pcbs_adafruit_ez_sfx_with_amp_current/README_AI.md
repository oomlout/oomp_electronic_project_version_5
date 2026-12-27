<!-- oomp:reference:start -->
# Adafruit EZ SFX with Amp

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_audio_fx_sound_board_pcbs_adafruit_ez_sfx_with_amp_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_audio_fx_sound_board_pcbs_adafruit_ez_sfx_with_amp_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `c1b51dd28d9f1b4939512e48b8d70a3da3cd7b8cc8f971bda6e46e8a74545664`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_audio_adafruit` · partial · machine · 232 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

U3 specifies TS2012 on an AUDIOAMP_TPA2012D2 symbol. Confirm the fitted WQFN20 variant and pinout.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_audio_fx_sound_board_pcbs_adafruit_ez_sfx_with_amp_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [CONTROL0](oomp_normalized/presentation/functional_blocks.html#B20) | Serial and audio | RX_5V reaches RX via D2. TX is direct. L_AC and R_AC also feed U3. CS selects flash. GPIO, PWRBUTTON and rails share this row. |
| [GPIO1](oomp_normalized/presentation/functional_blocks.html#B21) | Trigger inputs | GPIO0_0 through GPIO0_10 reach U2 and R9 to R11. GPIO0_12 drives the LED branch. RST also reaches R2. |
<!-- catalogue-blocks:end -->
