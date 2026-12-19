# Unified Darling Framework (UDF)

**An FSA-managed integration workspace for Darling, Darwin/XNU research, and related developer tooling.**

UDF coordinates related repositories through explicit component boundaries, source provenance, compatibility contracts, and repeatable validation. It is an integration framework—not a claim that all components already build together or that experimental projects are interchangeable with the primary Darling runtime.

## Goals

- Keep Darling as the primary Linux-hosted macOS-compatibility foundation.
- Track Darwin/XNU sources and kernel experiments as distinct components.
- Treat GDB/debugging support as developer tooling with its own upstream and licensing obligations.
- Preserve ARM64/embedded, alternative-XNU, and ISIM work as separately validated experimental tracks.
- Make source revisions, upstream relationships, licenses, and validation status auditable.
- Use FSA for repository governance and orchestration; perform compilation and runtime tests in UDF build infrastructure.

## Component map

| Component | Role | Initial treatment |
|---|---|---|
| [darling](https://github.com/Interested-Deving-1896/darling) | Primary runtime/userspace | Primary foundation |
| [darling-newlkm](https://github.com/Interested-Deving-1896/darling-newlkm) | XNU/Mach/BSD/IOKit kernel research | Separate kernel track |
| [darling-gdb](https://github.com/Interested-Deving-1896/darling-gdb) | GDB adaptations for Darling/Mach-O debugging | Developer tooling |
| [Darwin_Computa](https://github.com/Interested-Deving-1896/Darwin_Computa) | Darwin computing research | Scope to be clarified |
| [darling-xnu](https://github.com/Interested-Deving-1896/darling-xnu) | XNU source integration | Primary XNU reference candidate |
| [darling_embedded](https://github.com/Interested-Deving-1896/darling_embedded) | Experimental ARM64/QEMU Darwin environment | Experimental, isolated |
| [darling-xnu-alt](https://github.com/Interested-Deving-1896/darling-xnu-alt) | Alternative XNU line | Experimental, isolated |
| [isim-darling-xnu](https://github.com/Interested-Deving-1896/isim-darling-xnu) | ISIM-specific XNU line | Experimental, isolated |

The source branches intentionally differ. See [the component registry](components/sources.json). Do not assume branch names or histories are interchangeable.

## Architecture and integration policy

See [Architecture](docs/ARCHITECTURE.md), [Build and validation](docs/BUILD-AND-VALIDATION.md), and [provenance policy](docs/PROVENANCE.md).

**No bulk merge is performed by this bootstrap.** Components remain independently versioned until an explicit integration decision is documented and tested. Embedded/alternative XNU work does not silently replace the primary runtime or XNU baseline.

## Current status

This initial coordination layer establishes component metadata, architecture boundaries, validation scaffolding, and contribution guidance. It does not yet provide a unified binary, supported end-user distribution, or passing cross-component build/runtime compatibility.

## Contributing

Update provenance and validation evidence with every integration change. Keep CI read-only, avoid secrets in pull-request workflows, and require independent review. See [CONTRIBUTING.md](CONTRIBUTING.md).
