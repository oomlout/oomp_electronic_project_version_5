<!-- oomp:reference:start -->
# Adafruit TS2012 TPA2012 Class D Audio Amp

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_tpa2012_or_ts2012_breakout_pcb_adafruit_ts2012_tpa2012_class_d_audio_amp_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_tpa2012_or_ts2012_breakout_pcb_adafruit_ts2012_tpa2012_class_d_audio_amp_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `f9630b8360671e54fd16acef01d019fb659de0f679562c1060266a4daa2fa3c9`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_audio_adafruit` · proposed · machine · 67 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_tpa2012_or_ts2012_breakout_pcb_adafruit_ts2012_tpa2012_class_d_audio_amp_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B4) | Stereo input and mode | Four differential input contacts feed C5–8. Separate shutdowns and GAIN0/1 pull to VDD. SW1 can ground gain lines. |
<!-- catalogue-blocks:end -->
