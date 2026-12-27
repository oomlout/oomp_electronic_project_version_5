<!-- oomp:reference:start -->
# Papilio Audio Wing

[Definition](../../config/part_details/oomp_project_github_sparkfun_papilio_audio_wing_papilio_audio_wing_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_papilio_audio_wing_papilio_audio_wing_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `9cb72471d8e6aaa8177fc9fd87e940ed7e5986a747d8a82000ea7d8ba3d8dc70`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_audio_sparkfun` · proposed · machine · 38 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_papilio_audio_wing_papilio_audio_wing_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B3) | Sleeve return and spare rail | Pin 1 reaches both jack sleeves. Pin 3 is labelled 3.3V with no peer. Pins 2 and 4 are open. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B4) | Dual jack and sense | A1± and A2± reach ring and tip via separate RC branches. A1SEN and A2SEN reach ring switches. |
<!-- catalogue-blocks:end -->
