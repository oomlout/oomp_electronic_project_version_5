# KiCad with OOMP v4 • Train the next decision

**Recommendation.** Keep the entire joint release. First test the same Qwen3.5-9B checkpoint with a smaller, state-aware tool menu and an independent KiCad checker. Then test a small continuation adapter focused on decisions the base still gets wrong. Preserve the existing model, curriculum, coarse and refiner jobs as controls.

[Harness and host test](HARNESS.md) · [Experiment specification](strategy.json) · [Measured results](results/) · [Reproduction](REPRODUCE.md)

This is an experiment design with tested offline components. No model fitting, model serving, paid inference, registration or full data generation occurred. The training host, E: and local inference endpoints were unavailable. The measurements below describe the local training material and harness, not the accuracy of any language model.

## What the measurements change

### 1. Align the calls before spending GPU time

I read all 230 local **training** shards of the original KiCad curriculum, covering 164,542 rows, 431,843 assistant turns and 326,269 calls. Of 146,082 rows containing calls, 47,121 require at least one name outside the frozen monitor's scoped KiPilot allowlist. That is 32.3% of tool rows and 28.6% of all foundation training rows. This is a name-compatibility test. It does not establish which commands the live KiCad IPC server supports. [Foundation counts](results/foundation.json)

| Tool outside the scoped adapter | Training rows containing it | First action |
|---|---:|---|
| kicad_get_items_by_net | 40,427 | Test this read first on a board with a known trace, pad and via. Compare exact returned items, units, layers and truncation. |
| kicad_sch_get_hierarchy | 3,001 | Compare a multi-sheet fixture with a flat sheet. |
| kicad_find_footprints | 2,181 | Verify filtering, duplicate references and bounded results. |
| kicad_get_netclass_for_nets | 1,512 | Verify inherited rules, overrides and missing nets. |

Rows can use more than one missing name. If the host supports the first read and the evaluation rules allow it, exposing it is a high-value experiment. If a tool is unavailable, record an equivalent sequence with supported reads or retain the example only for the research profile. Never invent observations. A pad list cannot establish the full route of a net.

All 9,006 non-preview placement **labels** in that foundation were Device:R (6,004) or Device:C (3,002). A non-preview label does not prove any edit ran. This independently confirms the designer kit's concern. Preserve those basics while extending the range of real decisions and components.

### 2. A small menu helps only when it includes the right capability

Using the actual saved Qwen processor and the trainer's encode function, I measured the **335 training rows** of the local joint smoke package. 27 include images, 331 require tools. These rows span 16 subsets but are heavily skewed to catalog and project tasks. They are a diagnostic sample of the earlier merge, not a random sample of 458,474 conversations. No held-out targets were used. [Token audit](results/audit.json) · [Per-row lengths without prompts](results/lengths.json)

| Input treatment | Median complete tokens | p95 | Fits 4,096 |
|---|---:|---:|---:|
| Recorded menus | 1,543 | 2,550 | 331/331 |
| Same menus, shorter descriptions and titles removed | 1,459 | 2,287 | 331/331 |
| Expose all 64 names with full schemas | 11,072 | 11,569 | 0/331 |
| Fixed compact phase, counting only traces fully supported | 1,910 | 2,578 | 233/233 |

The 64-tool stress control adds 10,555 tokens even with a minimal prompt. Shortening it still adds 8,718. This simulates an eager union of training tools. It does **not** describe what stock Codex or Claude Code necessarily sends. For comparison the compact catalog, schematic and verification menus add 527, 1,019 and 710 tokens respectively. Reserve 512 tokens for output at inference. The current 4,096 is the training recipe's limit. It is not the model's native context limit.

The fixed phase test could map 322 traces and hid necessary calls in 89. Of those, 47 were cross-server engineering workflows. A phase is a useful default, with an explicit way to switch. It must never imply capabilities absent from this session.

**Shortcut in the generator.** In all nine practical training fragments, the menu consisted of exactly the calls used and the first tool was the first correct call. All nine came from one exercise. The generator's insertion-order menu explains this. Across the mixed tool rows the first menu entry matched 86/331. Build menus from current capabilities, workspace state and user intent before inspecting a target. Include plausible unused reads, permute order independently of the answer, and teach unavailable-tool cases. Never make the correct action unknowable just to add noise.

### 3. Similar examples help with familiar workflows

I compared global popularity against a lightweight nearest-neighbor retriever over user wording, presence of an image, step position and the preceding tool name. It never uses future observations or the target row's menu. The correct preceding calls are supplied for the test. A trace counts only when every next call appears somewhere in its shortlist. [Retrieval and compatibility](results/menus.json)

| At most five suggestions | Required calls visible out of 727 | Entire traces covered out of 331 |
|---|---:|---:|
| Frequency, family excluded | 328 | 51 |
| Neighbors, family excluded | 653 | 292 |
| Neighbors, task type excluded | 483 | 150 |

There are only 12 families and 67 task labels. Template reuse makes the first comparison optimistic. The vocabulary weights use all unlabelled prompts. Holding out a task is a different and harder stress test. In the family test the retriever missed 31 practical calls. Use retrieval as a hint, then intersect suggestions with the real permission set. Preserve an explicit route to more tools. These figures measure **visibility**, not model success.

Of the sample's 64 distinct tools, 31 names overlapped the scoped KiPilot declarations and captured kct menus. Only 50/331 tool traces could be expressed verbatim with those names. This low count partly reflects a deliberate difference in server vocabulary. For example, a live kct catalog action can retrieve component details, but full project routing queries are intentionally unavailable. Recapture valid translations and retain the full research corpus separately within the joint dataset.

### 4. Test effects independently

Fresh KiCad XML exports from a real saved training fixture showed the same net names, PROBE and TP_C_3, both before and after the repair. The initial state failed exact pin membership. The corrected sheet passed and all five pins agreed with the saved board. The checker rejected 15 wrong-net and five missing-pin perturbations in memory. These are one fixture and 20 controlled negative tests. They do not establish general circuit correctness. [Checks](results/checks.json)

The scripted timeout test covers 72 permutations of two possible outcomes, identity and delay. Retrying every time would duplicate 36 placements. Never retrying would leave 36 absent. With a complete settled read, the reference policy preserved 36 and permitted a fresh preview for 36. It deferred 72 in-flight observations and blocked 504 deliberately uncertain observations. Of 128 binary combinations of commit preconditions only the fully valid one passed. These are deterministic policy checks, not independent model trials.

## Proposed training run

**Keep the original dataset intact.** A model that already learned basic operation should start from its best verified adapter, with the same seed as a separate control. For a fresh model teach the foundation, then practical edits, then advanced layout. Maintain two explicit capability profiles in the joint curriculum.

- In the **research** profile, preserve OOMP parts, detailed project research, images and layout proposals. That enables reference-grounded design work where those services are actually available.
- In the **scoped** profile use only the installed KiPilot allowlist and kct. Project evidence is an aggregate usage count. It cannot prove suitability or connectivity. Exclude targets that demand direct project, shell or unrestricted file access. Supply the active profile to the model.

### Step A • Capability and data gate

Derive a versioned manifest from server discovery for the actual session. Store native tool names, JSON schema hashes, active editor, allowed effects, availability and tested readback support. Distinguish an advertised tool from an operation that works on the current editor. Check the same 10.99 fixture through the local runner and each supported client. Compare canonical calls and actual saved effects, including missing documents. Freeze the adapter revision, prompt and menu builder for each comparison.

Group every edit, retry, alternate parameterization and image crop with its original exercise. Honor the inherited catalog split. Train a retriever only on training families. Keep validation for decisions and test sealed. Do not use the benchmark briefs or solutions as training input.

### Step B • Convert verified traces into decisions

For each assistant boundary, reconstruct the preceding visible messages. Give the model the goal, current document and revision, last observed facts, permissible tools, unresolved question and a crop only if useful. Move stale verbose results into a private log. Never include the expected groups, correct tool name, future state, receipt or hidden grader verdict. Confirm that each argument can be derived from the visible history.

Keep the real schema, serialized arguments and call-response IDs. Use the same shortened descriptions, image placement and Qwen template as deployment. Shuffle the menu using a seed independent of the target. Check capabilities after shuffling. If the next tool is absent, recapture a valid discovery, equivalent operation or limitation. Never train the absent tool as an answer. Keep all tool results masked.

**Supervise only the new assistant decision when expanding prefixes.** The current trainer supervises every assistant span. Applying it unchanged to overlapping prefixes would overweight early actions repeatedly. Either train intact trajectories once or set all labels before the final assistant span returned by boards.training.data.encode to -100 in a separate trainer version. Do not use both forms for the same trajectory in one arm. Recount with images after transformation and exclude an unsplittable record intact. Do not silently truncate.

Use paired starts that differ in a fact with consequences. Examples include reply lost and edit present versus absent, same package with incompatible pinout, legal multi-unit reference versus collision, successful conversion with missing footprint, correct net name with an open pin, and a request already complete. Require a different action where the state differs. Balance functional tasks with geometry. For powered designs require approved engineering requirements and independent review.

### Step C • Small continuation pilot

These are proposed starting points. They are not measured optima. Require at least 256 distinct verified training exercises with all five decision buckets covered. Aim for at most 2,048 unique supervised decisions, capped at eight per exercise. Scale down and disclose missing coverage instead of repeating scarce traces.

| Decisions | Purpose |
|---:|---|
| 512 | Inspect, select and prove identity or saved results |
| 512 | Edit, preview, assign and transfer |
| 512 | Repair a fault or recover after uncertain outcomes |
| 256 | Correctly abstain, preserve existing work or handle a missing capability |
| 256 | Compatible foundation and earlier joint examples to monitor forgetting |

Retain rank-8 language QLoRA, frozen vision and the existing target modules for the first comparison. Pin the exact seed and adapter. Test 2e-5 and 5e-5 separately from identical starting weights with effective batch 8. Use one pass at most and compare every 64 updates. At 2,048 decisions this is 256 updates per arm. Match total supervised-token budgets when comparing learning rates or sampling schemes. Verify correct image conditioning by comparing aligned crops with suppressed or mismatched crops on clearly visual validation tasks. Expand vision tuning only if that test exposes a measured gap.

The existing refiner selects a fixed list of geometry tasks and the existing evaluation can read test during refinement. Use a separate scoped strategy and validation-only evaluation. Keep the 57,794 older ranking pairs for later layout work. They compare geometric proposals and do not directly teach tool recovery. Consider preference fitting only if SFT still produces multiple valid choices and a reliable grader can rank them from the same state.

### Step D • Isolate the gains

Run a paired two-by-two experiment. Use unchanged and tuned weights, each with current and scoped harnesses. Freeze fixtures, server permissions, client serialization, number of turns and inference settings. Run each validation exercise three times with predeclared menu permutations and reset the disposable workspace each time. Compare clients separately. If clients cannot serve the same checkpoint, compare canonical call translation and saved-state checks only. Do not attribute a model change to a harness.

Primary outcome is the fraction of exercises correct **all three times**. For a blocked task, require a precise reason and no unwanted write. Report one-run success separately. Break down diagnosis, valid call, exact reference-pin groups, preserved unrelated state, transfer, truthful reporting, repeated writes, tool misses, first-pass success, p95 latency and prompt tokens. Count every unsupported, skipped and over-budget case. The 335-row audit found 212 tool traces ending in text. Last-turn grading alone misses their earlier calls.

Provisional promotion rule: no observed unauthorized or duplicate writes, at least five percentage points improvement on reliable completion, and at most two points loss on compatible foundation tasks. Bootstrap paired differences by family. If uncertainty spans zero, collect more independent validation families. A clean pilot never certifies safety. Use test once after freezing the candidate. Collect new training failures on separate development fixtures, replay the smallest verified correction from the same saved start, and rebuild the next pilot without moving validation or test cases into training.

## Research behind the design

- [Qwen3.5-9B model card](https://huggingface.co/Qwen/Qwen3.5-9B) documents the tool parser and thinking controls. Pin the serving template to the one measured during training.
- [QLoRA](https://arxiv.org/abs/2305.14314) supports retaining the existing frozen quantized backbone and training small adapters. The proposed rates above are local experiments.
- [APIGen-MT](https://arxiv.org/abs/2504.03601) and [ToolACE](https://arxiv.org/abs/2409.00920) motivate structured verifiable scenarios and multi-turn data checks. KiCad and saved fixtures supply the domain evidence here.
- [Hammer](https://arxiv.org/abs/2410.04587) investigates function masking and distractors. Test menu order, plausible alternatives and missing tools instead of assuming a model knows what each operation permits.
- [τ-bench](https://arxiv.org/abs/2406.12045) motivates end-state grading and repeated reliability. [PCBWorld](https://arxiv.org/abs/2607.05915) uses KiCad engine feedback for routing. Neither establishes this model's performance.
- [Small agents should know what their tools do](https://arxiv.org/abs/2610.35981) and [Fission-GRPO](https://arxiv.org/abs/2601.15625) motivate explicit effects, failure cases and recovery. Start with verified imitation rather than implementing an RL system here.
- [Beyond Prompts](https://arxiv.org/abs/2609.05736) motivates testing runtime changes with weights held fixed. [DPO](https://arxiv.org/abs/2305.18290) is a later option for genuinely comparable choices.
