<!-- oomp:reference:start -->
# Qwiic RFID IDXXLA

[Definition](../../config/part_details/oomp_project_github_sparkfun_spark_fun_qwiic_rfid_id_xxla_qwiic_rfid_idxxla_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_spark_fun_qwiic_rfid_id_xxla_qwiic_rfid_idxxla_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `d6662a1d1c928b34db6fc5485c693fb7e3dc4351fd41ab80ff7c09ccb00df178`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_rfid_reader_i2c_sparkfun` · proposed · machine · 81 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_qwiic_rfid_id_xxla_qwiic_rfid_idxxla_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J3](oomp_normalized/presentation/functional_blocks.html#B3) | I2C and supply | SCL/SCK and SDA/MOSI share programming pins. J8 adds MISO and reset. |
| [J1](oomp_normalized/presentation/functional_blocks.html#B9) | RFID antenna 1 | ANT1 reaches the corresponding U2 reader contact. |
| [J5](oomp_normalized/presentation/functional_blocks.html#B10) | Control and status | Use the control or status pins · Exposes ~{INT} · connects to U1 ATTINY84-ARDUINO |
| [J6](oomp_normalized/presentation/functional_blocks.html#B11) | RFID antenna 2 | ANT2 reaches the corresponding U2 reader contact. |
| [J7](oomp_normalized/presentation/functional_blocks.html#B12) | Control and status | Use the control or status pins · Exposes ~{RST} · connects to J8 AVR_SPI_PROG_3X2TESTPOINTS / R2 10k |
<!-- catalogue-blocks:end -->
