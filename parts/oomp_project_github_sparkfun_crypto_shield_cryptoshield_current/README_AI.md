<!-- oomp:reference:start -->
# cryptoshield

[Definition](../../config/part_details/oomp_project_github_sparkfun_crypto_shield_cryptoshield_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_crypto_shield_cryptoshield_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `0d7b4e5cf2feb95d47e783ec89d5b4633b80edce94d6a523a5b5b9f799784f60`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_security_shield_i2c_sparkfun` · proposed · machine · 186 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_crypto_shield_cryptoshield_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U4](oomp_normalized/presentation/functional_blocks.html#B17) | Arduino security interface | SCL_IN and SDA_IN share the rows with reset, RX and VCCIO. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B18) | RTC backup | VBAT reaches the clock backup branch. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B19) | Clock and status | 32KHZ and SQW reach the RTC. PP also reaches S2. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B20) | Bus and antenna | SCL/SDA share the row with ANT1 and ANT2 from U3. |
| [J1](oomp_normalized/presentation/functional_blocks.html#B33) | Unassigned debug lands | The debug footprint has no assigned nets in the available CAD. |
<!-- catalogue-blocks:end -->
