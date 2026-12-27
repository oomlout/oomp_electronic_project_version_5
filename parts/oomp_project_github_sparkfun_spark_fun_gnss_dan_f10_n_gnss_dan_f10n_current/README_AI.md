<!-- oomp:reference:start -->
# GNSS DAN-F10N

[Definition](../../config/part_details/oomp_project_github_sparkfun_spark_fun_gnss_dan_f10_n_gnss_dan_f10n_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_spark_fun_gnss_dan_f10_n_gnss_dan_f10n_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `116ba822ab07bd6d098ca155f86a0889c3db4e86738e446a0542bed881844d40`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_gnss_usb_sparkfun` · proposed · machine · 180 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_gnss_dan_f10_n_gnss_dan_f10n_current/functional_blocks.html

### Component corrections

The original BOM is preserved. Use these corrections when selecting parts.

- D2 — CAD specifies BAT60A. The BAT54W match is unsupported despite the shared SOD-323 package.
- D3 — CAD specifies BAT60A. The BAT54W match is unsupported despite the shared SOD-323 package.
- D5 — CAD specifies PMEG4005EJ. The BAT54W match is unsupported despite the shared SOD-323 package.
<!-- catalogue-blocks:end -->
