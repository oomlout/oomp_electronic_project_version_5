<!-- oomp:reference:start -->
# Adafruit STEMMA Audio Amp

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_stemma_audio_amp_pcb_adafruit_stemma_audio_amp_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_stemma_audio_amp_pcb_adafruit_stemma_audio_amp_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `b3d82f55889d6a8f262edb14d67452a3c3e225ae1c70830b1a122ad867b281a6`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_audio_adafruit` · proposed · machine · 54 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_stemma_audio_amp_pcb_adafruit_stemma_audio_amp_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B4) | Amplifier input | SIGNAL reaches R4 and couples via C2 and R1 to IN+. VIN and GND are shared with X4. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B5) | Audio in and speaker out | SIGNAL feeds R4. Pins 4 and 5 carry VO+ and VO- after FB1 and FB2, also on X2 in reverse order. |
<!-- catalogue-blocks:end -->
