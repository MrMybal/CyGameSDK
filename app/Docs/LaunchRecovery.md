# Build and launch troubleshooting

Current source/catalogue version: 0.32.0. See the root [README](../../README.md)
for setup and [CompletionMilestones](CompletionMilestones.md) for historical
feature milestones. Historical local archives are not executable replacements
for the current source/catalogue.

The human troubleshooting page is in the [local CyDoc manual](../../Documentation/Documentation.html#/en/troubleshooting).

## Portable Windows preview

The v0.32.0 Windows ZIP supplies Editor/CLI and the complete offline manual.
Extract it into a new writable folder. Native editing, assistant and MCP need no Python
or library checkout. Install the Microsoft C++ x64 runtime if missing. Compute workers
need Python 3.11+ and app/setup_mcp.ps1. Do not copy an installed virtual environment.

## A fresh source checkout

The repository does not include CyGameEditor.exe or the private runtime. Build
with app/build.ps1 and prepare optional compute-worker dependencies with app/setup_mcp.ps1.
The native executable is written to the repository root. Verify dependency paths,
the Visual Studio C++ workload and the Windows SDK when compilation fails.

## Launching

Open CyGameEditor.exe or Lancer.cmd from the built project. The launcher quotes
its absolute path and sets the working directory. An immediate launch failure
is reported in its console. Logs from the native host are local under data/logs.

If Windows reports an access error, confirm that the expected executable exists,
inspect its file permissions and the relevant Windows/security application logs.
Treat application-control decisions separately from malware scan results. Do not
rename an older binary or disable protections to work around a launch failure.
Keep source, catalogue and executable versions matched and rebuild from reviewed
source when replacement is necessary. Preserve project, asset and settings data.

English is the default/fallback UI language. A language explicitly saved in Options
is retained on the next normal launch. Capture and automated test hosts use isolated
roots and do not overwrite the user's preferences or layout.

## Local build retention

On 2026-11-28 the user requested removal of obsolete build trees, duplicate
checkouts, historical packages/backups and disposable QA captures to recover disk
space. Historical milestone documents describe earlier local artifacts; those
artifacts need not still exist after this cleanup.

The retained native build is `runtime/build/dependencies-130-075`; its verified
output is `runtime/qa-dependencies-130-075`. The installed root executables remain
unchanged. Required clean sources are `runtime/dependencies/cyui-1.3.0`,
`runtime/dependencies/cymcp-0.7.5` and `runtime/dependencies/cydoc`.
`runtime/python` and `.CyDocBuild/node_modules` remain available for workers and
help generation. The latest source checkpoint remains in `runtime/milestones`.

For an incremental rebuild from the existing configured tree:

~~~powershell
cmake --build runtime/build/dependencies-130-075 --config Release --parallel 4
~~~

Read `runtime/active-release.json` and `data/reports/build-cleanup-result.json`
for the retained paths and cleanup record. Avoid restoring deleted historical
copies or retaining every raw BMP capture. Never follow an app/Python junction
when cleaning an obsolete QA folder.
