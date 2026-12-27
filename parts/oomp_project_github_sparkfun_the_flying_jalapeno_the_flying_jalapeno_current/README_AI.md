<!-- oomp:reference:start -->
# The Flying Jalapeno

[Definition](../../config/part_details/oomp_project_github_sparkfun_the_flying_jalapeno_the_flying_jalapeno_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_the_flying_jalapeno_the_flying_jalapeno_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `50396aa6aa582576175f502083c929984ca56502bbde1ec5c6af37c404c060e1`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_controller_test_fixture_sparkfun` · proposed · machine · 364 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_the_flying_jalapeno_the_flying_jalapeno_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP4](oomp_normalized/presentation/functional_blocks.html#B67) | Fixture I/O | SCL1 and SDA1 reach U5. PB1 to PB3 share JP3. Three UART pairs, A0 to A12 and V1/V2 reach the fixture. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B68) | AVR programming | PB1, PB2, PB3 and RESET reach U1. The serial programming pins also reach JP4. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B69) | FTDI serial | Q1 and Q6 couple the serial pair. Check DTR and FTDI_VCC. |
<!-- catalogue-blocks:end -->
