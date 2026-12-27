<!-- oomp:reference:start -->
# MG2639 Cellular Shield

[Definition](../../config/part_details/oomp_project_github_sparkfun_mg2639_cellular_shield_mg2639_cellular_shield_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_mg2639_cellular_shield_mg2639_cellular_shield_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `55b4e62b2dcdbd9bfd426a88e94aa5dd3b71753bf4527329b001d0dda0362ded`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_shield_cellular_sparkfun` · proposed · machine · 232 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_mg2639_cellular_shield_mg2639_cellular_shield_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP5](oomp_normalized/presentation/functional_blocks.html#B35) | Modem audio | EAR_L to U3. GND to U1. MIC_N0 to U3. MIC_P0 to U3. MIC_P1 to U3. RECN to U3. RECP to U3. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B36) | Supply contact | GND to U1. Net-(JP1-Pad2) to JP1. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B37) | Modem GPIO | GPIO1/SCL and GPIO2/SDA reach U3 as alternate labels. Confirm mode, SYSRST and VDDIO. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B38) | Serial access | RX2-2.8V to U3. TX2-2.8V to U3. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B39) | USB data | R10 and R11 couple pins 4 and 3 to USB- and USB+. Verify ground and supply separately. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B40) | Arduino host | RXI and TXO plus RX-SOFT, TX-SOFT, GRX-SOFT and GTX-SOFT require routing checks. RING and ON/OFF are separate. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B41) | High side serial | GND to U1. Net-(JP8-4) to SJ8. RX-HV to U2. TX-HV to U2. |
<!-- catalogue-blocks:end -->
