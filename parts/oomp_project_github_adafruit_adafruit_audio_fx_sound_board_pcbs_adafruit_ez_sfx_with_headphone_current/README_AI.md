<!-- oomp:reference:start -->
# Adafruit EZ SFX with Headphone

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_audio_fx_sound_board_pcbs_adafruit_ez_sfx_with_headphone_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_audio_fx_sound_board_pcbs_adafruit_ez_sfx_with_headphone_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `27d0af65dc321e61d21d78a2313ed1d6d8416b9abd8e621b4832ad1c70c5a229`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_audio_adafruit` · proposed · machine · 187 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_audio_fx_sound_board_pcbs_adafruit_ez_sfx_with_headphone_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [CONTROL0](oomp_normalized/presentation/functional_blocks.html#B14) | Playback and audio | L_AC/R_AC via C1/C2. TX direct, RX via D2. CS reaches flash. GPIO 11/13/14, PWRBUTTON, VIN, VBUS. |
| [GPIO1](oomp_normalized/presentation/functional_blocks.html#B15) | Playback GPIO | GPIO0_12 reaches R8 and GREEN0. RST reaches XRESET. Other GPIO contacts expose 0–10. |
<!-- catalogue-blocks:end -->
