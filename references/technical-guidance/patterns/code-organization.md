# Where should this code live?

Use when proposing the first layout or when a change raises a real placement, naming, reuse or dependency question. For an ordinary edit with a clear owner, keep the existing layout and use the [implementation checks](../../development/implementation.md#revisit-module-boundaries-as-features-grow).

## Start with the work

1. Trace one current task from its entry point through the code that makes the decision to the result and its test. Inspect project instructions, package manifests, public imports and adjacent tests. For a new project use the agreed workflow, runtime and interfaces. Label proposed paths.
2. Separate independently built or run components where that distinction helps. Inside a component, group code that serves one responsibility and usually changes together. A remote service may need only a client in this repository. A local function may need no directory at all.
3. Choose names that let someone predict the contents from the path. Use English names for new files and folders. Reuse the project's task, node and tool identifiers where natural. Follow language and repository conventions. If several nodes share a module, keep their searchable function names. Avoid vague catch-all names and repeating every directory name in the filename.
4. Check import direction separately from execution order. A workflow may supply an adapter to a node. The adapter can then be tested without importing the workflow. If two modules import each other, identify who owns the shared decision. Move it to that owner or pass the needed operation or value through the caller. Introduce a shared module only for an actual shared responsibility.

## Decide whether a split helps

> “Let users change how retrieved documents are ranked without switching the search service.”

Suppose `retrieval.py` currently sends the query, parses the provider response and scores matches. Search for `retrieve_documents` and inspect its callers. If the new scoring rule changes independently and can be tested on normalized matches, propose `ranking.py` alongside `retrieval.py`. Keep the existing callable as the entry point. Let `retrieval.py` call the ranking function. Keep provider parsing out of `ranking.py`.

If the project only forwards a provider's sort option, record that option in the [tool entry](../../plans/tools-and-services.md) and keep the existing file. If the distinction is unclear after inspecting the interface, ask “Should the application rank returned matches itself, or use the provider's existing order?”

- Split when independent responsibilities need separate changes or tests. File length prompts inspection. It supplies no automatic cutoff.
- Consolidate duplicate implementations of the same policy. Keep similar-looking code separate when it answers different questions.
- Group related files when one feature requires searches across unrelated folders. Flatten directories that add no useful distinction. Avoid allocating a file per function or a directory per layer by default.

## Verify the proposal

Show the affected paths, what stays public and the trade-off. Record approved structural decisions in [code-structure](../../plans/code-structure.md). A planning request ends at the proposal and review. During authorized implementation, locate the change by its planned identifier, check imports and public callers, and run the relevant tests. In the ranking example, verify the ranking function on fixed inputs and check the original retrieval entry with a representative response.

Naming references, checked 2026-12-14 — [Python module and package names](https://peps.python.org/pep-0008/#package-and-module-names) and [package names and their callers](https://go.dev/blog/package-names). For dependency design see [explicit dependencies and separation of concerns](https://learn.microsoft.com/en-us/dotnet/architecture/modern-web-apps-azure/architectural-principles).
