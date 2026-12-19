# UDF architecture

## Layered model

1. **Coordination layer:** component registry, integration contracts, compatibility matrix, validation orchestration, and provenance.
2. **Primary runtime:** Darling provides Linux-hosted macOS application compatibility and userspace/runtime work.
3. **Darwin/XNU research:** XNU-derived kernel sources and experiments remain separate from the userspace runtime. Document interfaces and build assumptions before coupling.
4. **Developer tooling:** Darling-aware GDB and related debug workflows are optional tooling, not a runtime prerequisite.
5. **Experimental platforms:** ARM64/QEMU/embedded, alternative-XNU, and ISIM tracks are independent targets with explicit maturity labels.
6. **Host/build environment:** Linux distributions, compiler/toolchain versions, dependencies, packaging, and execution environments are selected per target profile.

## Integration rules

- Never combine unrelated source histories merely to create a monorepo appearance.
- Prefer pinned revisions, explicit patch queues, or well-defined submodule/vendor references after approving a maintenance model.
- Keep experimental kernels and platform tracks behind separate build profiles.
- Do not claim macOS API, ABI, kernel, GUI, or application compatibility without executable tests and recorded results.
- Document relevant boundaries: loader/runtime, syscall, Mach/BSD services, IOKit, debugger protocol, and packaging.
- Record unsupported combinations as unsupported.

## Target profiles

| Profile | Initial scope | Maturity |
|---|---|---|
| linux-darling-runtime | Darling runtime on supported Linux hosts | Primary |
| xnu-kernel-research | Kernel source build and isolated tests | Research |
| darling-debug | Debugger/tooling compatibility | Optional |
| arm64-embedded-qemu | Experimental ARM64/QEMU environment | Experimental |
| xnu-alternative | Alternative XNU branch evaluation | Experimental |
| isim-xnu | ISIM-specific kernel evaluation | Experimental |

## Decisions still required

- Resolve every source ref to a full commit SHA and pin it.
- Select a single source-consumption model: submodules, subtree snapshots, FSA-managed imports, or generated source manifest.
- Clarify Darwin_Computa's purpose and the relationship among the three XNU lines.
- Establish supported Linux hosts/toolchains and an actual end-to-end integration target.
