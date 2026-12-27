<!-- oomp:reference:start -->
# micro SD Shield

[Definition](../../config/part_details/oomp_project_github_sparkfun_micro_sd_shield_micro_sd_shield_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_micro_sd_shield_micro_sd_shield_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `002c7542a859f3406431f35edc11e7a811b3984e440340a275dcc70943824c45`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_storage_shield_spi_sparkfun` · proposed · machine · 113 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_micro_sd_shield_micro_sd_shield_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U2](oomp_normalized/presentation/functional_blocks.html#B4) | Arduino storage bus | MISO, MOSI, SCK and CS carry card traffic alongside digital I/O and power. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B5) | Host breakout | A0–5 reach the host. Check the shared pin labels before bus use. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B6) | Host serial row | RX and TX share D2–7. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B7) | Power and control | VIN, IOREF, RES and supply contacts reach the host. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B8) | Card and host buses | SCK, MOSI, MISO and CS serve the card. SCL and SDA also reach this row. |
| [J1](oomp_normalized/presentation/functional_blocks.html#B15) | Serial programming | MISO, MOSI and SCK share the programming rows with reset, supply and ground. |
<!-- catalogue-blocks:end -->
