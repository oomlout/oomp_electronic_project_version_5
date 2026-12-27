<!-- oomp:reference:start -->
# Lily Pad MP3a

[Definition](../../config/part_details/oomp_project_github_sparkfun_lily_pad_mp3_player_lily_pad_mp3a_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_lily_pad_mp3_player_lily_pad_mp3a_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `9f0b320b2a1ce23d9da3f91360e327ac1c8702f2ef2c3fdf35d6e797fc7518b8`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_audio_sparkfun` · proposed · machine · 332 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_lily_pad_mp3_player_lily_pad_mp3a_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B50) | FTDI access | VIN feeds U2. FTDI-DTR uses R20/R21 before C4 to RST. RXI uses R22 to TRIG5. TXO shares TRIG4 and optional SJ3. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B51) | Battery power | VBATT reaches U2, S1 and the battery socket. Other contact is ground. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B61) | AVR programming | MISO, MOSI and SCK plus reset, 3.3V and ground reach ATMEGA328 U1 for in-system programming. |
<!-- catalogue-blocks:end -->
