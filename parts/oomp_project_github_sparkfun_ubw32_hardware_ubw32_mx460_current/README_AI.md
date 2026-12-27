<!-- oomp:reference:start -->
# UBW32 MX460

[Definition](../../config/part_details/oomp_project_github_sparkfun_ubw32_hardware_ubw32_mx460_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_ubw32_hardware_ubw32_mx460_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `cbf3de6747180be1eb764d0501aa956d41efed759a69a83da34b107b7b19559b`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_pic32_sparkfun` · proposed · machine · 317 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_ubw32_hardware_ubw32_mx460_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [GND0](oomp_normalized/presentation/functional_blocks.html#B23) | Rail access | GND to U1. |
| [UNK3.3](oomp_normalized/presentation/functional_blocks.html#B24) | Rail access | 3.3V to U1. |
| [UNK5](oomp_normalized/presentation/functional_blocks.html#B25) | Rail access | 5V to U2. |
| [J1](oomp_normalized/presentation/functional_blocks.html#B26) | External input | Parallel with J2 upstream of D1. Check polarity and selector settings. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B27) | VBUS link | A shunt can tie VBUS to 5V_ALT. Verify source selection and backfeed risk. |
| [J6](oomp_normalized/presentation/functional_blocks.html#B28) | USB fanout | D+ and D- share both sockets. Check USBID and VBUS before using a connector. |
| [J5](oomp_normalized/presentation/functional_blocks.html#B29) | PIC programming | PGC, PGD and VPP reach the PIC32 alongside RB0 to RB2 and the target rails. |
| [J3](oomp_normalized/presentation/functional_blocks.html#B30) | PIC32 I/O | RA6 and RA7 through RG15 include RC13 and RC14 on the oscillator path. Check clock loading. |
| [J4](oomp_normalized/presentation/functional_blocks.html#B31) | PIC32 I/O | RA0 through RG9 include the shared VPP reset and programming path. |
<!-- catalogue-blocks:end -->
