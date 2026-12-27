<!-- oomp:reference:start -->
# Spark Fun Photon Wearable Shield

[Definition](../../config/part_details/oomp_project_github_sparkfun_photon_wearable_shield_spark_fun_photon_wearable_shield_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_photon_wearable_shield_spark_fun_photon_wearable_shield_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `94d537adf6ba90f2949c53e574894f5e2f287aa61c5e8099a369618025fd10f4`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_passive_adapter_sparkfun` · proposed · machine · 96 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_photon_wearable_shield_spark_fun_photon_wearable_shield_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP25](oomp_normalized/presentation/functional_blocks.html#B1) | Analog and serial row | A0 to A5, DAC, RX, TX and WKP share the row with VIN and ground. |
| [JP26](oomp_normalized/presentation/functional_blocks.html#B2) | Digital and battery row | D0 to D7 accompany reset, VBAT, 3V3 and ground. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B27) | Photon VIN | VIN reaches one host contact and the matching outer pad. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B28) | Photon A2 | A2 reaches one host contact and the matching outer pad. |
| [JP11](oomp_normalized/presentation/functional_blocks.html#B29) | Photon A1 | A1 reaches one host contact and the matching outer pad. |
| [JP12](oomp_normalized/presentation/functional_blocks.html#B30) | Photon A0 | A0 reaches one host contact and the matching outer pad. |
| [JP13](oomp_normalized/presentation/functional_blocks.html#B31) | Photon 3V3 | 3V3 reaches one host contact and the matching outer pad. |
| [JP14](oomp_normalized/presentation/functional_blocks.html#B32) | Photon RST | RST reaches one host contact and the matching outer pad. |
| [JP15](oomp_normalized/presentation/functional_blocks.html#B33) | Photon VBAT | VBAT reaches one host contact and the matching outer pad. |
| [JP16](oomp_normalized/presentation/functional_blocks.html#B34) | Photon GND | GND reaches one host contact and the matching outer pad. |
| [JP17](oomp_normalized/presentation/functional_blocks.html#B35) | Photon D7 | D7 reaches one host contact and the matching outer pad. |
| [JP18](oomp_normalized/presentation/functional_blocks.html#B36) | Photon D6 | D6 reaches one host contact and the matching outer pad. |
| [JP19](oomp_normalized/presentation/functional_blocks.html#B37) | Photon D5 | D5 reaches one host contact and the matching outer pad. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B38) | Photon GND | GND reaches one host contact and the matching outer pad. |
| [JP20](oomp_normalized/presentation/functional_blocks.html#B39) | Photon D4 | D4 reaches one host contact and the matching outer pad. |
| [JP21](oomp_normalized/presentation/functional_blocks.html#B40) | Photon D3 | D3 reaches one host contact and the matching outer pad. |
| [JP22](oomp_normalized/presentation/functional_blocks.html#B41) | Photon D2 | D2 reaches one host contact and the matching outer pad. |
| [JP23](oomp_normalized/presentation/functional_blocks.html#B42) | Photon D1 | D1 reaches one host contact and the matching outer pad. |
| [JP24](oomp_normalized/presentation/functional_blocks.html#B43) | Photon D0 | D0 reaches one host contact and the matching outer pad. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B44) | Photon TX | TX reaches one host contact and the matching outer pad. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B45) | Photon RX | RX reaches one host contact and the matching outer pad. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B46) | Photon WKP | WKP reaches one host contact and the matching outer pad. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B47) | Photon DAC | DAC reaches one host contact and the matching outer pad. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B48) | Photon A5 | A5 reaches one host contact and the matching outer pad. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B49) | Photon A4 | A4 reaches one host contact and the matching outer pad. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B50) | Photon A3 | A3 reaches one host contact and the matching outer pad. |
<!-- catalogue-blocks:end -->
