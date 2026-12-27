<!-- oomp:reference:start -->
# Spark Fun NEO D9 S

[Definition](../../config/part_details/oomp_project_github_sparkfun_spark_fun_u_blox_neo_d9_s_spark_fun_neo_d9_s_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_spark_fun_u_blox_neo_d9_s_spark_fun_neo_d9_s_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `200108607a7454b5f2012a8fd55c2309e1b77d73c333c590cc3fc3d15e4c494a`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_gnss_correction_receiver_sparkfun` · proposed · machine · 148 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_u_blox_neo_d9_s_spark_fun_neo_d9_s_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J8](oomp_normalized/presentation/functional_blocks.html#B2) | Mode select I/O | RXD2 and TXD2 share J5. RXD1, TXD1, SCL and SDA share the SPI interface with J7. |
| [J7](oomp_normalized/presentation/functional_blocks.html#B2) | Mode select I/O | RXD1 and TXD1 share SPI data. SCL/SCK and SDA/CS are mode dependent. Check ANT_PWR and SAFEBOOT. |
| [J5](oomp_normalized/presentation/functional_blocks.html#B22) | Second UART | GND to U1. Net-(J5-Pad3) to UNK3V3. RXD2 to J8. TXD2 to J8. |
<!-- catalogue-blocks:end -->
