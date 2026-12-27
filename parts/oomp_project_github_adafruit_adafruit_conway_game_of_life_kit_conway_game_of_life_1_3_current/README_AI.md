<!-- oomp:reference:start -->
# Conway Game of Life 1.3

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_conway_game_of_life_kit_conway_game_of_life_1_3_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_conway_game_of_life_kit_conway_game_of_life_1_3_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `97f20f85ea9b9350cbb198375f66f347549dc3e07cc90e6ee8de56f023b6a3d2`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_lighting_matrix_adafruit` · partial · machine · 145 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Binary Eagle source. Exported schematic and copper only, original terminal groups unverified.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_conway_game_of_life_kit_conway_game_of_life_1_3_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [E0](oomp_normalized/presentation/functional_blocks.html#B20) | Tile E | Duplicate BCAST, ERX, V+ and ground lands connect neighbouring tiles. |
| [N0](oomp_normalized/presentation/functional_blocks.html#B21) | Tile N | Duplicate BCAST, NRX, V+ and ground lands connect neighbouring tiles. |
| [S0](oomp_normalized/presentation/functional_blocks.html#B22) | Tile S | Duplicate BCAST, SRX, V+ and ground lands connect neighbouring tiles. |
| [W0](oomp_normalized/presentation/functional_blocks.html#B23) | Tile W | Duplicate BCAST, WRX, V+ and ground lands connect neighbouring tiles. |
| [PWR0](oomp_normalized/presentation/functional_blocks.html#B24) | Tile supply | V+ feeds IC2. The second contact is ground. |
| [ICSP0](oomp_normalized/presentation/functional_blocks.html#B25) | AVR programming | SCK, MISO, MOSI and reset reach the AVR with supply and ground in the exported schematic. |
<!-- catalogue-blocks:end -->
