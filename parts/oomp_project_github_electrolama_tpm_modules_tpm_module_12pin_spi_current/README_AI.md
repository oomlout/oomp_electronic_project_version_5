<!-- oomp:reference:start -->
# TPM Module 12 Pin SPI

[Definition](../../config/part_details/oomp_project_github_electrolama_tpm_modules_tpm_module_12pin_spi_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_electrolama_tpm_modules_tpm_module_12pin_spi_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `43313e819192db622ceed44b8d28e838a8fd83360c2930c35638ad18360112ef`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_security_module_spi_electrolama` · proposed · proposal · 38 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Source marked untested. Verify VDD, the fitted SLB9670 variant, exposed pad 33 and the J1.10 key against assembly evidence.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_electrolama_tpm_modules_tpm_module_12pin_spi_current/functional_blocks.html
<!-- catalogue-blocks:end -->
