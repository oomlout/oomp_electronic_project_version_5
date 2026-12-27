<!-- oomp:reference:start -->
# Brain Machine

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_brain_machine_kit_brain_machine_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_brain_machine_kit_brain_machine_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `16afe666fa8b09b9979d740f4eee8aaf492a588eb1cce80817996ab3b71e104c`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_wearable_audio_adafruit` · partial · machine · 42 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

missing pad -0.1 | split or absent net GND at -0.1 | terminal difference GND [('-0', '1'), ('HYPHEN0', '1')] | Binary Eagle source. Exported schematic and copper only, original terminal groups unverified. | PCB electrical contacts without schematic membership | Binary Eagle. Confirm the HYPHEN0 and -0 ground aliases and source topology.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_brain_machine_kit_brain_machine_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [HYPHEN0](oomp_normalized/presentation/functional_blocks.html#B5) | Ground access | Connect the common return · Exposes GND |
| [+0](oomp_normalized/presentation/functional_blocks.html#B6) | Power rails | Exposes VCC |
| [-0](oomp_normalized/presentation/functional_blocks.html#B7) | Ground access | Connect the common return · Exposes GND |
| [L+0](oomp_normalized/presentation/functional_blocks.html#B8) | Left light drive | R4 connects the left positive contact to PB3. |
| [L-0](oomp_normalized/presentation/functional_blocks.html#B9) | Ground access | Connect the common return · Exposes GND |
| [R+0](oomp_normalized/presentation/functional_blocks.html#B10) | Right light drive | R3 connects the right positive contact to the SCK line shared with ISP. |
| [R-0](oomp_normalized/presentation/functional_blocks.html#B11) | Ground access | Connect the common return · Exposes GND |
<!-- catalogue-blocks:end -->
