<!-- oomp:reference:start -->
# Simon Tilts

[Definition](../../config/part_details/oomp_project_github_sparkfun_simon_tilts_simon_tilts_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_simon_tilts_simon_tilts_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `b13823c5dd63cbe5c9025e7a16e68a69034b272905df64f406680824ca48b046`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_controller_game_sparkfun` · proposed · machine · 134 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_simon_tilts_simon_tilts_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP4](oomp_normalized/presentation/functional_blocks.html#B19) | Digital I/O | A3–5, D9, PB6, PB7 and MOSI reach the AVR. MOSI alone is a partial bus. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B20) | Serial access | RX-I and TX-O reach the AVR. DTR couples through C2. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B24) | Serial programming | MISO, MOSI and SCK share the programming rows with reset, supply and ground. |
<!-- catalogue-blocks:end -->
