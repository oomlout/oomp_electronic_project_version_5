<!-- oomp:reference:start -->
# Qwiic MP3 Trigger

[Definition](../../config/part_details/oomp_project_github_sparkfun_qwiic_mp3_trigger_qwiic_mp3_trigger_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_qwiic_mp3_trigger_qwiic_mp3_trigger_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `46ccc6ec3bb2bd748fda4a37452003f0bb93670c6b193694e30aa5fcd77deba9`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_audio_sparkfun` · proposed · machine · 170 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_qwiic_mp3_trigger_qwiic_mp3_trigger_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J3](oomp_normalized/presentation/functional_blocks.html#B3) | Trigger bus | SCL and SDA join U4 and J2/J4. JP9 supplies the 2.2k pull-ups when bridged. |
| [J10](oomp_normalized/presentation/functional_blocks.html#B17) | Reset | RST reaches U4, J7 and the R8 pull-up. |
| [J5](oomp_normalized/presentation/functional_blocks.html#B18) | Interrupt | U4 INT has a 10k pull to 3.3V through JP8 if closed. |
| [J11](oomp_normalized/presentation/functional_blocks.html#B19) | Trigger returns | Four ground contacts beside the trigger inputs. |
| [J12](oomp_normalized/presentation/functional_blocks.html#B20) | Audio triggers | TRIGGER1 to TRIGGER4 reach U4. TRIGGER1 shares the ISP MISO pin. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B21) | Line outputs | C3 and C6 couple VOUTL and VOUTR to AC-L and AC-R, also on J8. |
| [JP12](oomp_normalized/presentation/functional_blocks.html#B22) | Speaker pair | OUT+ and OUT- share J9 and the U1 bridge outputs. |
<!-- catalogue-blocks:end -->
