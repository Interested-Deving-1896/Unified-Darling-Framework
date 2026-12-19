# Source provenance and licensing

The registry in [components/sources.json](../components/sources.json) records repository URL, observed source ref, component role, status, and known caveats. It is an initial inventory, not a legal conclusion or immutable source lock.

Before importing, copying, redistributing, or combining code:

1. Resolve the source ref to a full commit SHA and record it.
2. Inspect root and nested LICENSE/COPYING/NOTICE files and per-file SPDX/copyright headers.
3. Identify vendored dependencies, generated code, submodules, Git LFS objects, and upstream patch provenance.
4. Record local modifications and their relationship to upstream.
5. Confirm that the distribution model satisfies applicable license and notice obligations.
6. Preserve attribution and notices; do not relicense components by implication.

## Initial observations

- Darling and darling_embedded root LICENSE files identify GNU GPL version 3.
- darling-gdb's COPYING identifies GNU GPL version 2.
- Darwin_Computa's README describes GPL-2.0; complete licensing and provenance still require inspection.
- The initial probe did not establish a root license for darling-newlkm, darling-xnu, darling-xnu-alt, or isim-darling-xnu. **Unknown is not permission to redistribute.**
- darling_embedded documents third-party/kernel dependencies; those require separate license and provenance review.

These observations must be checked against complete source trees and upstream notices before source copying or distributable artifacts.
