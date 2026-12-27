<!-- oomp:reference:start -->
# Tiny FPGA A Programmer

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_circuit_python_jtag_tiny_fpga_a_programmer_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_circuit_python_jtag_tiny_fpga_a_programmer_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `08a4e193d23fbbf455d6afe8138fe39a4c142d9cf433e1f367d1e5bb72025d1b`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_programmer_usb_jtag_adafruit` · proposed · machine · 53 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_circuit_python_jtag_tiny_fpga_a_programmer_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J4](oomp_normalized/presentation/functional_blocks.html#B4) | PIC GPIO | GND and +3V3 accompany RA5, RA4, RC0 and RC1. The last pair shares J3 programming data and clock. VPP is absent. |
| [J3](oomp_normalized/presentation/functional_blocks.html#B5) | PIC programming | VPP reaches U1 MCLR. ICSPDAT and ICSPCLK share RC0 and RC1 with J4. Pins 2 and 3 carry +3V3 and GND. Pin 6 is isolated. |
| [J2](oomp_normalized/presentation/functional_blocks.html#B6) | Target JTAG | All four sites expose TMS, TCK, TDI, GND and TDO in order. U1 RC5 through RC2 carry the four signals. |
<!-- catalogue-blocks:end -->
