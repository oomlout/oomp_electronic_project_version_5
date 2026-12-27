<!-- oomp:reference:start -->
# wavtrigger

[Definition](../../config/part_details/oomp_project_github_sparkfun_wav_trigger_wavtrigger_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_wav_trigger_wavtrigger_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `e2e8c6ff0aedb9161f511a05a75bb499fb19ab2036773327b7f979045a1fb09a`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_audio_playback_sparkfun` · partial · machine · 338 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

U2 MIC5323-3.3 value overrides MIC5205 device. Confirm the regulator and BP pin.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_wav_trigger_wavtrigger_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J5](oomp_normalized/presentation/functional_blocks.html#B85) | Speaker output | SPKR+ and SPKR- reach U6. Neither is the ground return. |
| [J9](oomp_normalized/presentation/functional_blocks.html#B86) | VIN input | GND to U2. VIN to U1. |
| [J8](oomp_normalized/presentation/functional_blocks.html#B87) | Play status | +5V to U1. GND to U2. PLAYOUT to U4. VCC to U2. |
| [J4](oomp_normalized/presentation/functional_blocks.html#B88) | Serial link | TXD is direct. R15 links pin 4 to RXD. SJ2 can join pin 3 and +5V. |
| [J6](oomp_normalized/presentation/functional_blocks.html#B89) | Trigger inputs | TRIG08 through TRIG15 each use 100 ohms. VCC bias resistors are DNP. |
| [J7](oomp_normalized/presentation/functional_blocks.html#B90) | Trigger inputs | TRIG00 through TRIG07 each use 100 ohms. VCC bias resistors are DNP. |
<!-- catalogue-blocks:end -->
