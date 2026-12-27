<!-- oomp:reference:start -->
# Qwiic Shield for Photon

[Definition](../../config/part_details/oomp_project_github_sparkfun_qwiic_shield_for_photon_qwiic_shield_for_photon_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_qwiic_shield_for_photon_qwiic_shield_for_photon_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `85133e9ddf67c8315489f7aae16fc34966ac926ff0036e0aa99cd84ad6da21af`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_passive_adapter_i2c_sparkfun` · proposed · machine · 130 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_qwiic_shield_for_photon_qwiic_shield_for_photon_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B1) | Photon I²C | SCL and SDA reach D1 and D0. Pins 1 and 2 share GND and VCC. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B2) | VCC taps | All assigned contacts share VCC. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B3) | GND taps | All assigned contacts share GND. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B4) | Isolated lands | No external signal group on these contacts. Check any added wiring separately. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B5) | Isolated lands | No external signal group on these contacts. Check any added wiring separately. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B6) | Isolated lands | No external signal group on these contacts. Check any added wiring separately. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B7) | Isolated lands | No external signal group on these contacts. Check any added wiring separately. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B8) | Isolated lands | No external signal group on these contacts. Check any added wiring separately. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B9) | Isolated lands | No external signal group on these contacts. Check any added wiring separately. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B10) | Photon host | D0/SDA and D1/SCL reach JP2. VCC and GND reach JP3 and JP4. |
<!-- catalogue-blocks:end -->
