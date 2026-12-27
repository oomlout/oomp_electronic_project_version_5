<!-- oomp:reference:start -->
# Myo Ware Proto Shield

[Definition](../../config/part_details/oomp_project_github_sparkfun_myo_ware_proto_shield_myo_ware_proto_shield_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_myo_ware_proto_shield_myo_ware_proto_shield_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `f5f8a582ee8735039eefb2869f52ae7bee7994f1a66cee3edeb88477e9911082`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_passive_adapter_prototype_sparkfun` · proposed · machine · 132 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_myo_ware_proto_shield_myo_ware_proto_shield_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP10](oomp_normalized/presentation/functional_blocks.html#B1) | Isolated lands | No external signal group on these contacts. Check any added wiring separately. |
| [JP11](oomp_normalized/presentation/functional_blocks.html#B2) | Isolated lands | No external signal group on these contacts. Check any added wiring separately. |
| [JP12](oomp_normalized/presentation/functional_blocks.html#B3) | Isolated lands | No external signal group on these contacts. Check any added wiring separately. |
| [JP13](oomp_normalized/presentation/functional_blocks.html#B4) | REFERENCE pair | Only pins 1 and 2 share REFERENCE. Other positions are unassigned. |
| [JP14](oomp_normalized/presentation/functional_blocks.html#B5) | END pair | Only pins 1 and 2 share END. Other positions are unassigned. |
| [JP15](oomp_normalized/presentation/functional_blocks.html#B6) | MID pair | Only pins 1 and 2 share MID. Other positions are unassigned. |
| [JP16](oomp_normalized/presentation/functional_blocks.html#B7) | Isolated lands | No external signal group on these contacts. Check any added wiring separately. |
| [JP17](oomp_normalized/presentation/functional_blocks.html#B8) | Isolated lands | No external signal group on these contacts. Check any added wiring separately. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B9) | Isolated lands | No external signal group on these contacts. Check any added wiring separately. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B10) | Isolated lands | No external signal group on these contacts. Check any added wiring separately. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B11) | Isolated lands | No external signal group on these contacts. Check any added wiring separately. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B12) | Isolated lands | No external signal group on these contacts. Check any added wiring separately. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B13) | Isolated lands | No external signal group on these contacts. Check any added wiring separately. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B14) | Isolated lands | No external signal group on these contacts. Check any added wiring separately. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B15) | Isolated lands | No external signal group on these contacts. Check any added wiring separately. |
| [JP18](oomp_normalized/presentation/functional_blocks.html#B16) | Processed row | VCC, GND and SIG pass between JP18 and JP19. |
| [JP19](oomp_normalized/presentation/functional_blocks.html#B17) | Processed row | VCC, GND and SIG pass between JP18 and JP19. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B18) | Raw contacts | RAW_EMG, SHIELD_PWR and GND pass between JP1 and JP2. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B19) | Raw contacts | RAW_EMG, SHIELD_PWR and GND pass between JP1 and JP2. |
<!-- catalogue-blocks:end -->
