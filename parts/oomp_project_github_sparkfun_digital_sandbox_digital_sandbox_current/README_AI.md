<!-- oomp:reference:start -->
# Digital Sandbox

[Definition](../../config/part_details/oomp_project_github_sparkfun_digital_sandbox_digital_sandbox_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_digital_sandbox_digital_sandbox_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `5cf8f60e7082f174daca5ee4934374fc6f0eebe1db5dcc0c5ecec859b8196a8f`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_controller_education_sparkfun` · proposed · machine · 240 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_digital_sandbox_digital_sandbox_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP3](oomp_normalized/presentation/functional_blocks.html#B44) | Analog pair | A4 and A5 reach U2 with GND and U7 output. No named bus pair is established by these nets. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B45) | Switched load | One pin reaches Q2 drain and another D5 anode. Check VCC and load return before attaching hardware. |
| [J1](oomp_normalized/presentation/functional_blocks.html#B46) | AVR programming | D11, D12 and D13 share the AVR programming row with RST, GND and VCC. |
<!-- catalogue-blocks:end -->
