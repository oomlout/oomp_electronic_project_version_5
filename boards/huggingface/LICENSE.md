# Rights and acknowledgments

This dataset contains material derived from multiple electronics projects. No single license is asserted for all conversations, derived geometry, artwork or other contributions. The Hub metadata uses `other` to identify this mixed and unresolved status.

## Electronic designs

The [source index](provenance/sources.csv) lists all represented repositories. The [board manifest](provenance/boards.jsonl) maps individual board records to source locations, labels and fingerprints. Source designs, names, logos and schematic artwork can carry different terms. Their authors and rights holders retain their respective rights. Inclusion in the index does not grant permission to redistribute those materials.

Repository-level permission, attribution and share-alike requirements have not been verified. The field `rights_status` records this as `unreviewed`. Review source terms and any separate notices covering hardware, documentation, graphics and derived material before redistribution. Preserve applicable notices and identify modifications, including conversion, cropping and reconstruction. If exclusions are needed, rebuild affected subsets, counts, examples and manifests under a new release ID.

## KiPilot interface

The tool descriptions and input schemas in [tools.json](kipilot/tools.json) are selected from [KiPilot MCP v0.4.0](https://github.com/belaszalontai/kipilot-mcp), distributed under the [Apache License 2.0](kipilot/LICENSE.txt). The selection, function wrappers and per-example menus are adaptations for static training. The KiPilot license does not establish terms for any of the circuit designs.

## Attribution

When sharing results, credit OOMP KiCad Design, KiPilot MCP and the authors of any illustrated source designs. The worked example uses the [SparkFun Qwiic Spectral Sensor AS7265x](https://github.com/sparkfun/Qwiic_Spectral_Sensor_AS7265x). For reproducibility include the dataset repository, commit, split and example ID. Please report attribution or source issues to the publisher with the relevant board IDs.
