<!-- oomp:reference:start -->
# Adafruit WICED Wi Fi Feather

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_wiced_wi_fi_feather_pcb_adafruit_wiced_wi_fi_feather_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_wiced_wi_fi_feather_pcb_adafruit_wiced_wi_fi_feather_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `0e34de5cf31f95e0217213b44c474906904ca8fccb978c29e8d5d8861a8aba62`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_wifi_adafruit` · proposed · machine · 172 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_wiced_wi_fi_feather_pcb_adafruit_wiced_wi_fi_feather_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP3](oomp_normalized/presentation/functional_blocks.html#B12) | I2C, SWDIO and SPI3 | B6/B7 expose I2C. SWDIO pairs with JP2. B4/B5 reach the flash bus with DFU/SCK3 on JP1. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B13) | SPI access + UART serial | Exposes +3V3, A0/WAKEUP, A1/ADC1, A2/ADC2, A3/ADC3, A5/SCK1, A6/MISO1 and more · connects to U1 USI_WM-N-BM-09 / SW1 SWITCH_TACT_SMT4.6X2.8 |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B14) | SWD clock | SWCLK reaches the module clock pin. The SWDIO contact is on JP3. |
<!-- catalogue-blocks:end -->
