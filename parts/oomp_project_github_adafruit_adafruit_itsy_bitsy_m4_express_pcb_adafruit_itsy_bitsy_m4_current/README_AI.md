<!-- oomp:reference:start -->
# Adafruit Itsy Bitsy M4

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_itsy_bitsy_m4_express_pcb_adafruit_itsy_bitsy_m4_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_itsy_bitsy_m4_express_pcb_adafruit_itsy_bitsy_m4_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `d5543aa9e0a0fcfbae29b8113a4404db21325e69367e50688f2542ce691b68a2`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_samd_adafruit` · partial · machine · 153 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Verify IC1 74HCT1G125 against the AHC device before relying on logic compatibility.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_itsy_bitsy_m4_express_pcb_adafruit_itsy_bitsy_m4_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B10) | I²C access + UART serial | Exposes D5_5V, D7, D9, D10, D11, D12, D13 and more · connects to IC2 ATSAMD51G_TQFN48 / IC1 74HCT1G125DBV |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B11) | SPI access | Access the synchronous serial bus · Exposes +3V3, A0, A1, A2, A3, A4, A5 and more · connects to IC2 ATSAMD51G_TQFN48 / SW1 SPST_TACT-KMR2 |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B12) | SWD debug | Connect a debugger to clock and data · Exposes D3, D4, EN, SWCLK, SWDIO · connects to IC2 ATSAMD51G_TQFN48 / R1 100k |
<!-- catalogue-blocks:end -->
