<!-- oomp:reference:start -->
# BBB Breakout Cape

[Definition](../../config/part_details/oomp_project_github_sparkfun_beagle_bone_black_proto_cape_bbb_breakout_cape_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_beagle_bone_black_proto_cape_bbb_breakout_cape_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `86db6c54c4efcf2b026d995dcaf38500c716a7fbefd62030d54e594f456e4b69`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_prototype_shield_sparkfun` · proposed · machine · 225 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_beagle_bone_black_proto_cape_bbb_breakout_cape_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U$1](oomp_normalized/presentation/functional_blocks.html#B11) | BeagleBone cape rows | P8 and P9 carry GPIO, AIN0 to AIN6, SCL, SDA and supply connections. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B12) | Indicator contacts | JP1 reaches R7 and JP2 reaches R8 in the indicator branches. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B13) | Indicator contacts | JP1 reaches R7 and JP2 reaches R8 in the indicator branches. |
| [U$2](oomp_normalized/presentation/functional_blocks.html#B14) | Host breakout | BeagleBone cape contacts pass through to matching rows. |
| [U$3](oomp_normalized/presentation/functional_blocks.html#B15) | Host breakout | BeagleBone cape contacts pass through to matching rows. |
| [U$4](oomp_normalized/presentation/functional_blocks.html#B16) | Host breakout | Cape rows split SCL and SDA across the two headers with 3.3V and 5V supplies. |
| [U$5](oomp_normalized/presentation/functional_blocks.html#B17) | Host breakout | Cape rows split SCL and SDA across the two headers with 3.3V and 5V supplies. |
<!-- catalogue-blocks:end -->
