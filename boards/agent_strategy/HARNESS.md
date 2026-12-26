# A scoped KiCad harness for Qwen, Codex and Claude Code

Use one workspace controller around the existing KiPilot and kct adapters. The model proposes the next action. Deterministic code owns document identity, permissions, transaction state, tool dispatch and the saved-file checks. Put the same rules at the server boundary for all clients. The examples here are configuration guidance and test policies. No client settings were installed or modified.

## Session contract

1. Make a private copy of the fixture. Start one isolated KiCad endpoint. Confirm socket identity and the workspace root. Use one active document. Aggregate usage is the only project lookup in this profile.
2. Intersect the server's discovered tools with the supported profile, current editor and permissions. Pin the schemas and advertise only the intersection. Keep the full schemas at dispatch. Reject unknown argument fields, mismatched types, absolute paths and writes outside the working copy. A tool being listed does not grant approval.
3. Use a short phase-specific menu. Start around five tools. If a capability is missing, allow a deliberate menu change, up to eight, using the same permissions. A menu change is a controller operation. Do not train a fictional MCP name for it. On clients that cannot refresh tools, start a separate phase session with a verified state summary, or use a static small profile.
4. Return structured excerpts with identifiers, units, counts, completeness and the next available inspection. Preserve the unabridged response privately. Include source and revision for every cached fact. Invalidate dependent observations after changes. Omit previous screenshots unless relevant.
5. Serialize writes. A preview must match the exact canonical arguments, document and revision before a permitted commit. For supported preview tools use dry_run=true and check the response. A successful preview or queue acknowledgment is not evidence of a persisted edit.
6. On timeout hold further mutations. Wait for the operation to settle. Read the actual state. With no usable read capability, a truncated result, stale revision or ambiguous reference, stop and identify the missing evidence. The application must enforce single-writer or revision checks during commit. The example guard is a predicate, not a lock.
7. Save and close before file-based footprint changes. Compare expected, placed and failed references. Never convert over routed work. Reopen fresh artifacts and compare netlists, footprint IDs and numbered pads. Include unresolved ERC and DRC findings, any missing documents and any skipped checks.

### What the model sees

Use a short common instruction in a project-specific client profile. Keep the task brief separate from the observations. The following example contains only information available at a decision boundary.

> Work on the authorized KiCad workspace only. Use the current document and the listed tools. Inspect unknown state before editing. Preview supported changes. If a write times out, inspect the result before considering another write. Preserve correct work. Use identifiers from the observations. If the requested check is unavailable, say what is missing. Explain which saved result you verified and what is unresolved. Stop after meeting the request.

Example visible state

    Goal       Connect the selected LED cathode to the probe net once
    Workspace  unit, schematic active, revision 12
    Facts      D1 exists once. Identity and unit verified. The last write timed out.
    Unknown    Whether the intended wire exists
    Tools      Read symbols, read labels, inspect items, inspect netlist
    Limit      Item IDs do not prove pin membership. No edits while the last write is pending.

Split at a verified checkpoint. Reintroduce the design goal, exact references, selected package, which document is active, last persisted revision, unresolved discrepancy and remaining operations. A continuation must not be given a hidden solution or the answer-bearing name of its next action.

### What the controller retains

| State | Source and use |
|---|---|
| Workspace, editor, socket and file digest | Bind every request to the intended copy |
| Reference, unit, identity, origin, rotation, mirror, pin functions and numbers | Distinguish collisions and compute sheet endpoints |
| Last operation ID, canonical arguments, preview digest and observed revision | Detect replay, stale state and duplicate writes |
| Complete or truncated, fresh or stale, and pending effects | Decide whether absence is established |
| Original and current net groups, protected wires, ERC, DRC and pad maps | Grade outcomes independently |
| Actual authorization and allowed tools | Reject unsupported actions even if a model invents a name |

The model may receive observed facts from a supported inspection. Never expose private expected solutions or manufacture tool responses. The deployment controller needs a real verifier if the model is expected to claim exact connectivity. Until one exists, the honest result is that verification is incomplete.

### Suggested phase menus

Use full installed names at dispatch. The shortened labels below describe native calls.

| Phase | Start with | Expand when justified |
|---|---|---|
| Workspace | list_files, list_open_documents, open_document, sch_get_symbols | create_document only when absent, close_document |
| Component | oomp_parts, kipilot_lookup, lib_get_symbol | catalog pins and verify using the same oomp_parts action |
| Schematic | sch_get_symbols, lib_get_symbol, sch_get_items, sch_get_labels, sch_get_netlist | one appropriate previewable edit, then save |
| Transfer | list_files, kipilot_lookup, assign_footprint, create_pcb_from_schematic, check_board | reopen and inspect the PCB |
| Board | get_footprints, get_pads, get_nets, get_tracks | design rules, outline, preview one authorized edit |
| Verify | sch_get_netlist, sch_save, close_document, check_board | export and compare in the controller when supported |

Read operations and document transitions can have different effects. For example, closing an unsaved sheet and assigning a footprint are not read-only. A combined read/commit tool must be checked per argument. A prompt or a tool-name allowlist cannot enforce dry_run.

## Codex

On a disposable project profile, keep the existing server command, environment and private socket setup. Add enabled_tools to each existing server section. This is a read-only investigation example. It presumes the harness has already opened the intended document. Merge the keys into the existing sections instead of declaring duplicate TOML tables.

    [mcp_servers.kct]
    enabled_tools = ["list_files", "oomp_parts", "kipilot_lookup"]

    [mcp_servers.kipilot]
    enabled_tools = ["kicad_list_open_documents", "kicad_sch_get_symbols", "kicad_lib_get_symbol", "kicad_sch_get_netlist"]

Use the exact server IDs registered by the local harness. Restrict independent shell and editing capabilities separately. Review the effective list at session startup. [Codex configuration reference](https://developers.openai.com/codex/config-reference/) documents per-server allowlists and denylists.

## Claude Code

Keep the workspace-scoped server configuration and restrict MCP tools at the server or subagent level. A project-local read-only specialist can declare the following in its frontmatter once those exact server names have been verified.

    ---
    name: kicad-inspect
    description: Inspect a disposable KiCad schematic and identify missing evidence.
    tools: mcp__kct__list_files, mcp__kct__oomp_parts, mcp__kct__kipilot_lookup, mcp__kipilot__kicad_list_open_documents, mcp__kipilot__kicad_sch_get_symbols, mcp__kipilot__kicad_lib_get_symbol, mcp__kipilot__kicad_sch_get_netlist
    ---

With the CLI, --strict-mcp-config limits the configured MCP sources. --tools controls built-ins. --allowedTools handles prompting and should not serve as a capability filter. Tool discovery varies with client and model support. Check actual tool visibility on the selected client. [CLI reference](https://code.claude.com/docs/en/cli-reference) · [Subagent restrictions](https://code.claude.com/docs/en/sub-agents) · [MCP tool search](https://code.claude.com/docs/en/mcp)

## Local Qwen runner

For Qwen, I would control the message template and shortlist directly. Use the local processor, thinking off for this comparison, and one callable tool proposal at a time. A serving stack such as vLLM needs a compatible Qwen tool parser. Confirm that JSON booleans stay booleans, argument objects are decoded exactly once and tool IDs are paired. Recheck the actual transmitted prompt length because provider wrappers and image handling differ. [Qwen model card](https://huggingface.co/Qwen/Qwen3.5-9B) · [Anthropic guidance on concise tool responses](https://www.anthropic.com/engineering/writing-tools-for-agents)

In training an action is named kipilot__kicad_sch_get_symbols. The server is kipilot and the raw MCP tool is kicad_sch_get_symbols. Claude may expose mcp__kipilot__kicad_sch_get_symbols. Preserve these aliases in the client adapter and keep the canonical policy consistent. Only use equivalent operations. A direct oomp__get_component lookup can be recaptured through kct__oomp_parts with action details. The underlying output projections differ. A project route retrieval cannot be replaced with an aggregate usage lookup.

### Four-arm microtest on the host

Use probe.py with an explicitly selected loopback model. It sends synthetic text-only tasks to a compatible local server. No generated output is executed. Its four arms are the same phase menu with full or compact schemas, crossed with a short or expanded procedure prompt. Each arm gets 14 decision cases and three reproducible menu permutations. Temperature is zero. The harness checks the selected function, allowed parameters, exact required arguments or an explicit stop code. The scoring is deliberately strict and does not evaluate general engineering reasoning.

Use it as a low-cost filter before spending time on the full paired experiment in [the strategy](README.md). Inspect wrong writes and unjustified claims individually. Keep the probe cases out of training. They are development probes, not a sealed test set.
