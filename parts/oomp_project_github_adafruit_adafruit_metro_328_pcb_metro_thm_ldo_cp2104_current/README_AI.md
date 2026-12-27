<!-- oomp:reference:start -->
# Metro THM+LDO CP2104

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_metro_328_pcb_metro_thm_ldo_cp2104_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_metro_328_pcb_metro_thm_ldo_cp2104_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `d3527dc34de2b1d48bfe785dacc078d8c65b2bb23db1e3d62085f3387846f392`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_arduino_adafruit` · proposed · machine · 218 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_metro_328_pcb_metro_thm_ldo_cp2104_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [AD0](oomp_normalized/presentation/functional_blocks.html#B31) | Analog inputs | AD4/SDA and AD5/SCL also reach IOH0. AD0 to AD3 reach ZU4. |
| [IOL0](oomp_normalized/presentation/functional_blocks.html#B32) | Lower digital I/O | IO0 and IO1 carry serial signals to the USB bridge. IO2 to IO7 reach ZU4. |
| [POWER0](oomp_normalized/presentation/functional_blocks.html#B33) | Shield rails | VIN, 3.3V, ground and reset run to the shield. The +5V contact is separate from VIN. |
| [IOH0](oomp_normalized/presentation/functional_blocks.html#B34) | Upper digital I/O | AD4/SDA and AD5/SCL share AD0. SS, SCK, MOSI and MISO reach ZU4. |
| [ICSP0](oomp_normalized/presentation/functional_blocks.html#B35) | AVR programming | MISO, MOSI, SCK and reset reach ZU4 with VCCIO and ground. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B36) | Switch control | Switch contact shared with the T2 gate in the VIN path. |
<!-- catalogue-blocks:end -->
