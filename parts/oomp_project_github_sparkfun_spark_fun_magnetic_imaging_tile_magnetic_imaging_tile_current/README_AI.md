<!-- oomp:reference:start -->
# SparkFun Magnetic Imaging Tile - 8x8

[Definition](../../config/part_details/oomp_project_github_sparkfun_spark_fun_magnetic_imaging_tile_magnetic_imaging_tile_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_spark_fun_magnetic_imaging_tile_magnetic_imaging_tile_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `8345430b3cea8bad8395029996bf0ccd77c2302ff8c7c891efe87b6cdc544580`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_sensor_array_magnetic_sparkfun` · partial · machine · 348 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm AD7680 versus AD7940 at U106 before interpreting serial results.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_magnetic_imaging_tile_magnetic_imaging_tile_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J1](oomp_normalized/presentation/functional_blocks.html#B6) | Readout | SCLK, CS and MISO reach U106. No MOSI line. OUT is analog. CCLK and CCLR reach U104. |
<!-- catalogue-blocks:end -->
