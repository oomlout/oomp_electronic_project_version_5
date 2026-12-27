<!-- oomp:reference:start -->
# teensy pedal example

[Definition](../../config/part_details/oomp_project_github_sparkfun_proto_pedal_teensy_pedal_example_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_proto_pedal_teensy_pedal_example_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `7b631f1593bff4e80cd1864fbcb966fea0f62f3e22bae292a3013a611d0bf90e`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_audio_pedal_sparkfun` · partial · machine · 71 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Original layer 20 spans x 0 to 160 mm. RV1 to RV5 lie outside at negative x. The Teensy placeholder is also outside. Verify intended placement before reuse. Verify the enclosure outline before using these placements.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_proto_pedal_teensy_pedal_example_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J1](oomp_normalized/presentation/functional_blocks.html#B1) | Audio input | Feeds the audio path through coupling capacitor C2. |
| [J2](oomp_normalized/presentation/functional_blocks.html#B1) | Audio output | Takes the output through coupling capacitor C5. |
<!-- catalogue-blocks:end -->
