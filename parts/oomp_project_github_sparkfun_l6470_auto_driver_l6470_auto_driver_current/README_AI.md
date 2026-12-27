<!-- oomp:reference:start -->
# L6470 Auto Driver

[Definition](../../config/part_details/oomp_project_github_sparkfun_l6470_auto_driver_l6470_auto_driver_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_l6470_auto_driver_l6470_auto_driver_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `0ce721549ee771a9feaec3edc67b825715a95f6fe3d47d9df469bb6cb5b9052f`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_driver_stepper_sparkfun` · proposed · machine · 112 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_l6470_auto_driver_l6470_auto_driver_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP3](oomp_normalized/presentation/functional_blocks.html#B15) | Stepper status and control | BUSYN and FLAGN reach R1 and R2. RESETN and STCK reach U1. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B16) | Stepper status and control | BUSYN and FLAGN reach R1 and R2. RESETN and STCK reach U1. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B17) | Stepper SPI input | SDI, SCK and CSN reach U1 with OSCIN. D_RETURN depends on SJ3. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B18) | Stepper SPI cascade | SCK, CSN and OSCOUT reach U1. SJ3 routes SDO to SDO_DOWNSTREAM or D_RETURN. |
<!-- catalogue-blocks:end -->
