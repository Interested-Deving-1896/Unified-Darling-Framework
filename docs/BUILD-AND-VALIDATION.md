# Build and validation strategy

## What this repository currently validates

Initial CI checks coordination metadata and repository structure only. It does not build Darling, compile XNU, or prove runtime compatibility.

## Validation stages

1. **Metadata:** parse the registry, enforce required fields and unique IDs.
2. **Source integrity:** resolve configured refs, capture immutable SHAs, and verify source accessibility.
3. **Component-native builds:** run each project's documented build/test process in its supported environment.
4. **Interface tests:** validate documented boundaries between runtime, kernel services, debugger, and packaging.
5. **Platform matrix:** test profiles independently; experimental results must not be reported as primary-profile results.
6. **Integration acceptance:** require reproducible logs, artifact provenance, supported host/toolchain versions, and independent review.

## Safe CI policy

Pull-request workflows use read-only permissions, expose no secrets to fork-controlled code, and do not execute arbitrary untrusted PR scripts with privileged credentials. Expand CI incrementally after runner/resource requirements are understood.

## Initial local checks

```sh
python3 -m json.tool components/sources.json >/dev/null
python3 scripts/validate_registry.py
```

Component build instructions remain in their source repositories until target profiles and compatible toolchains are selected.
