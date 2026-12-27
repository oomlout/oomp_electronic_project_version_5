<!-- oomp:reference:start -->
# Red Board Artemis

[Definition](../../config/part_details/oomp_project_github_sparkfun_red_board_artemis_red_board_artemis_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_red_board_artemis_red_board_artemis_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `cb25b29aee9619018c0423661b170cb3ac2650c3e2291bb767cd94399f7e06b2`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_arduino_sparkfun` · proposed · machine · 331 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_red_board_artemis_red_board_artemis_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP12](oomp_normalized/presentation/functional_blocks.html#B1) | Upper digital | SCK, MISO and MOSI share the row with digital I/O and D14/SDA and D15/SCL. |
| [J1](oomp_normalized/presentation/functional_blocks.html#B35) | Rail link | 3.3V and VDD are separate contacts. |
| [J7](oomp_normalized/presentation/functional_blocks.html#B36) | Serial 0 | RXI-0 and TXO-0 reach U1. |
| [JP19](oomp_normalized/presentation/functional_blocks.html#B37) | Lower digital | D0/RXI-1 and D1/TXO-1 with digital lines 2 to 7. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B38) | Shield rails | VIN, 5V, VDD, reset and ground. |
| [J2](oomp_normalized/presentation/functional_blocks.html#B39) | SWD debug | SWDCK, SWDIO and reset reach U1 with VDD and ground. D19/A3 is also exposed. |
| [JP11](oomp_normalized/presentation/functional_blocks.html#B40) | Lower digital | D0/RXI-1 and D1/TXO-1 with digital lines 2 to 7. |
| [JP18](oomp_normalized/presentation/functional_blocks.html#B41) | Analog inputs | A0 to A5 are separate from D14/SDA and D15/SCL. |
| [JP13](oomp_normalized/presentation/functional_blocks.html#B42) | Analog inputs | A0 to A5 are separate from D14/SDA and D15/SCL. |
| [JP15](oomp_normalized/presentation/functional_blocks.html#B43) | Shield rails | VIN, 5V, VDD, reset and ground. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B44) | Upper digital | SCK, MISO and MOSI share the row with digital I/O and D14/SDA and D15/SCL. JP16 links the reference contact to ground. |
<!-- catalogue-blocks:end -->
