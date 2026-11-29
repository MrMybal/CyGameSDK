# CyGameSDK instructions for AI developers

Start with [AI_GUIDE.md](AI_GUIDE.md), then [app/AGENTS.md](app/AGENTS.md).
This repository is a reusable native game-editor foundation. A game-specific SDK
requires an adapter, real format/toolchain knowledge and verification against that game.

- Check `runtime/active-release.json`, `app/CyTool.json` and the running
  `editor_status` before assuming a version or capability. Currently the active
  source/catalogue/executable is 0.32.0 (CyUI 1.3.0 / CyMCPSDK 0.7.5).
  The user requested removal of obsolete local builds/backups on 2026-11-28;
  historical candidates including 0.19.0 are no longer stored locally. Its import
  source was adopted and verified in 0.20.0; read `app/Docs/CompletionMilestones.md`.
  Keep one active native build in `runtime/build/dependencies-130-075` and its
  verified output in `runtime/qa-dependencies-130-075`. Preserve required locked
  dependencies and `runtime/python`; avoid accumulating copies and raw QA captures.
- For a new game, follow `app/Docs/GameAdapterGuide.md` and fill in
  `app/Docs/GamePortingTemplate.md`. Use a separate destination authorized by the user.
  Do not overwrite this reusable foundation or the user's installed game files.
- CyMCPSDK supplies the shared Registry, assistant, CLI/MCP transports, Executor and
  owned process trees. The application owns durable jobs, identities and results.
  Read app/Docs/CyMCPSDKIntegration.md. Do not restore the retired Python runtime.
- CyUI supplies modular presentation and the pinned ImGui snapshot. Read
  `app/Docs/CyUIMigration.md`, `app/dependencies.lock.json`, then the locked CyUI
  checkout's `docs/AI_GUIDE.md` and `docs/MODULES.md` before native UI edits.
  Do not modify sibling repositories as part of this application.
- English is the source/default/fallback UI language, independent of Windows locale.
  Preserve an explicitly selected language and add other languages to the catalogue.
- `IGameAdapter` is a source-level extension seam, not automatic support for an
  arbitrary engine. Record remaining Sandbox assumptions before claiming support.
- Do not claim a working game parser/exporter/compiler/renderer because a menu,
  extension filter, graph node or capability flag exists. Verify real game output.
- Keep runtime and manifest/source versions matched. Preserve project/asset data.
  Do not rebuild or replace the user's running editor just to update documentation.

Legacy generic guide paths redirect to the current application contracts. Model
installers, CUDA and generation engines are not bundled. Use the application-specific
guides and exact dependency lock; do not modify sibling libraries.

Include root AGENTS.md and AI_GUIDE.md in future source distributions/checkpoints,
alongside the app documentation and examples. Historical archives remain unchanged.

Before designing cross-game mesh/skeleton/animation storage, read
app/Docs/CommonAssetFormat.md. Reuse the portable contract and preserve asset IDs
and unknown metadata. Conversion profiles are declarations, not game codecs.
The portable 0.1 component supplies interchange. Native 0.21 integrates a bounded
.cy3d editing/import/export profile; read app/Docs/Native3DAssets.md for its limits.

For 0.21 authoring, read app/Docs/AdvancedAuthoring.md and GameCodecs.md. Graph
simulation time is distinct from Core job scheduling. Object handles are transient;
keep type/budget checks, scoped macro expansion and source debugger mappings.
Honor generated-LOD stale flags and collision review markers after geometry edits.
No real game codec is bundled; require a chosen target, real fixtures and target
verification before claiming compatibility. Use the trusted source registry.

Native 0.22 animation tools: read app/Docs/AnimationTools.md. Keep fixed-root IK
scale/length bounds, sampled root-motion fingerprints and explicit loss reporting.
No game movement/physics binding follows merely from extracting a motion clip.

Native 0.23 graph types: read app/Docs/NamedGraphTypes.md. Keep libraries local,
nominal pin identity, context-aware schemas and function/macro/runtime inheritance.
Type edits must validate all uses atomically; never silently migrate user values.

Native 0.24 interfaces: read app/Docs/GraphInterfaces.md (Docs/GraphInterfaces.md
from app). Keep contracts local, signatures nominal and class bindings validated.
Interface calls dispatch through shared runtime objects; include every possible
implementation when detecting recursion. Carry the interface library through
function views, macros, clipboard merges and runtime children without duplicating
it in serialized function bodies. --test-interfaces controls only its own ImGui.

Native 0.25 signature migration: read app/Docs/SignatureMigration.md (Docs from app).
Migration is explicit preview/apply on one owning graph. Never migrate on load.
Recompute the candidate from the request; require its exact planHash and explicit
acceptLoss when connections/fallbacks are removed or reset. Keep closure across
interfaces, method overrides and shared bindings, one Undo and unknown metadata.
Do not change mode, kind, self, or foreach callback item/index/break contracts.
--test-migration uses only an isolated host's own ImGui input.

Native 0.26 type migrations: read app/Docs/TypeMigration.md (Docs from app).
Migrate one local enum/structure explicitly, retaining nominal ID/kind and unknown
metadata. Normalize dependent declaration defaults before resolving node descriptors.
Recompute/validate the candidate, require the exact planHash and explicit loss
acceptance, and keep one Undo. Do not migrate on load, cross-asset registries or
live runtime objects. A removed field referenced by struct.set blocks the plan.
--test-type-migration controls only its isolated host's own ImGui input.

Native 0.27 graph extraction: read app/Docs/GraphCollapse.md (Docs from app).
Collapse only supported pure dependency regions. Keep variable/boundary/execution
nodes outside and check dependencies per output pin, including independent UV
branches. Every export must use every selected node and incoming wire. Never prune
nodes or evaluate unused external inputs merely to construct a helper. Preserve
original node/link IDs, fallback values and metadata, deterministic generated IDs,
exact source/request hashes and whole-owner Undo. --test-collapse uses only its
isolated ImGui host's own canvas/modal/keyboard input. No engine codec is implied.

Native 0.28 call expansion: read app/Docs/GraphExpand.md (Docs from app).
Expand only pure local calls, retain their definition and every interior node.
Keep typed boundary reroutes, external wire IDs/defaults and original call JSON in
comment provenance. Every connected function output must read every wired argument;
include nested macro laziness and per-output UV dependencies. Recompute/validate the
candidate and runtime macro expansion, require the exact hash and keep one Undo.
--test-expand injects only its isolated host's own ImGui canvas/modal/key input.

Native 0.29 modular UI: use explicit CyUI targets and the dependency lock. Core
owns all document data/validation/Undo; CyUI owns common presentation/gestures.
Commit only completed edits and cancel stale/hidden Inspector drafts, including
ImGui deactivation replay. Preserve authored captions/IDs independently of locale.
Read app/Docs/CyUIMigration.md for the remaining API gaps and retained adapters.
--test-modules injects only its own isolated ImGui context, as do the other tests.

Native 0.30 editor tools: keep the exact CyUI lock and the C++20 CodeEditor bridge
isolated from the C++17 host/domain. Read app/Docs/CyUIMigration.md. Preserve typed
collection schemas, exact integers, graph-local nominal clipboard identities and
raw enum/RGB adapters. property_set_many and graph_layout_apply validate whole
batches and create one Undo. Synchronize hierarchy/table selection only when the
external ordered selection changes; never reorder SDK selection during drawing.
Generic CyUI node fragments are not runtime graphs: use the semantic exporter and
keep local declarations, values and comments. FilePicker listings are cached host
data; selection is not import. --test-modules and --test-source-only inject only
the isolated test host's own ImGui events.
