<!-- oomp:reference:start -->
# Audio Sound Breakout

[Definition](../../config/part_details/oomp_project_github_sparkfun_audio_sound_breakout_wtv020_sd_audio_sound_breakout_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_audio_sound_breakout_wtv020_sd_audio_sound_breakout_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `4402ed38588def54dcf799b4faf6e1ae96e717016bf5f72a6c646abf95386d0b`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_audio_sparkfun` · proposed · machine · 66 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_audio_sound_breakout_wtv020_sd_audio_sound_breakout_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B4) | Playback controls | PREV, PLAY, NEXT, BUSY, DIN and DCLK reach IC1. VCC supplies U2. The card bus is separate. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B5) | Speaker and PWM | SPK- and SPK+ reach IC1.8 and .7, PWM reaches PAD_EQO. RESET reaches C2 and Q1. NC is isolated. |
<!-- catalogue-blocks:end -->
