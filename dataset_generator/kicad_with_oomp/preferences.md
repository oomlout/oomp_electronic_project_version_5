# KiCad with OOMP • Geometric preferences

**{{count}} pairwise comparisons** drawn from the accompanying supervised placement and routing tasks.

{{counts}}

Each row contains a shared `prompt` message list, one-turn `chosen` and `rejected` message lists, images, tool_names, a reason, task, split, family, board_id and the corresponding supervised ID. Both candidates are dry-run requests. Join each branch to the same prompt and give the processor the same ordered [function menu](kipilot/tools.json) and images. Parse the serialized function arguments before template rendering. Exclude reason and validation_json from training inputs.

Placement compares two synthetic origins using a circular envelope, an exclusion disk and a board rectangle. The training origin is the midpoint of a reference pad pair. The pad offset comes from saved geometry. Among feasible origins the smaller pad-to-target distance wins. Routing compares polylines with an observed width and layer, a circular obstacle and an edge clearance. Feasibility takes precedence over total planar length. Equal and infeasible choices are excluded. Scores and coordinates are available in validation_json for independent evaluation.

These labels describe the stated geometric objective. They do not certify electrical performance, real board clearance or expert preference. No KiCad edits or DRC were executed. Preserve inherited board splits. Do not merge rejected answers into supervised targets or mix evaluation pairs with training conversations.

[Build report](provenance/build.json) · [Function mapping](kipilot/dispatch.json) · [Source terms](LICENSE.md)
