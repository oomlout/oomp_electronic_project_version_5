<!-- oomp:reference:start -->
# TPM Module 14 Pin LPC

[Definition](../../config/part_details/oomp_project_github_electrolama_tpm_modules_tpm_module_14pin_lpc_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_electrolama_tpm_modules_tpm_module_14pin_lpc_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `6f3c3bb72ac6d8adde1a36883a22520c5ffeeb40277b20b9570a1a8b0dedced0`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_security_lpc_electrolama` · proposed · machine · 48 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_electrolama_tpm_modules_tpm_module_14pin_lpc_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J1](oomp_normalized/presentation/functional_blocks.html#B2) | LPC host | LAD0 to LAD3, LPC_CLK, LPC_FRAME, LPC_RESET and SERIRQ reach IC1. The host supplies VDD. |
<!-- catalogue-blocks:end -->
