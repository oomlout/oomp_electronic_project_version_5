# Board definitions

One folder per OOMP project ID, including named historical revisions. Folder names follow the ordered non-empty taxonomy levels. The corresponding publication lives in [parts](../../parts/).

[ADXL345 example](oomp_project_github_adafruit_adafruit_adxl345_pcb_adxl345_stemma_qt_current/working.yaml) · [Original sources](oomp_project_github_adafruit_adafruit_adxl345_pcb_adxl345_stemma_qt_current/original/) · [Published board](../../parts/oomp_project_github_adafruit_adafruit_adxl345_pcb_adxl345_stemma_qt_current/README.md) · [Add a board](../../ADDING_PROJECTS.md)

| Path inside a board | Purpose |
| --- | --- |
| `working.yaml` above the CAD marker | Editable taxonomy, GitHub repository and ref, source file names, products, match decisions, production corrections and optional holder or pin reviews |
| `original/working.*` | Unmodified design files renamed consistently. Supporting sheets and libraries retain the paths referenced in the design. |
| `original/source_manifest.yaml` | Source identity, file hashes, source URLs when known and acquisition warnings |
| `working.yaml` inside the CAD markers | Generated evidence including geometry, mechanical drills, connector pads and component matches |

## Review prototyping holes

An Eagle design may use ordinary header footprints to draw connected strips of copper. Check the source schematic and every pad before excluding them from purchasing. The [large solderable breadboard](../part_details/oomp_project_github_sparkfun_solderable_breadboard_large_solderable_breadboard_large_current/working.yaml) has both commoned prototyping strips and actual screw-terminal positions.

```yaml
project_board_features:
- footprint: working-import-fps:1X05_NO_SILK
  references: [JP10]
  reason: Five prototyping holes on one copper strip.
  common_net: true
production_exclude_references: [JP10]
```

Use the exact footprint library ID and explicit board references. Keep existing production exclusions. The optional `common_net` check requires every pad to share one named net. Leave it off only when other evidence establishes the role, such as schematic notes for optional solder straps. An unknown reference, changed footprint or conflicting match stops the match pass. Reviewed features stay in CAD and layer views. They are omitted from the physical BOM and connector guide unless explicitly included in the guide. Rerun matching before refreshing the reference assets.

## Review a connector

Add this above the generated marker, substituting the real reference and physical pad number. Quote pin numbers. Set `include: false` to exclude a misidentified footprint. Review the net against the schematic before assigning a function.

```yaml
connector_overrides:
  J1:
    include: true
    pins:
      '2':
        name: SCL
        description: I2C clock
```

Run `make.bat <id> --assets-only` after changing a label. Use `make.bat <id>` after changing CAD so conversion and matching see the new source. The working copy under `parts/` is generated. If it was edited independently, reconcile the changes before rebuilding.

## Reading the CAD section

Measurements are millimetres, viewed from the front. The origin is the upper left of the Edge.Cuts bounds. X increases rightwards, Y downwards. Hole and pin positions use the same frame. The connector guide projects both faces and preserves KiCad pad numbers. The CSV retains full net names and face. Pin functions inferred from names require review.

`ready` means a usable outline was found. `missing_outline` retains the component inventory. `missing_cad` needs native or converted KiCad input. A named candidate is a suggestion. Only an accepted match gets an OOMP ID in the parts list.
