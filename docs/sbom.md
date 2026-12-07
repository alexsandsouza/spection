# SPECTION 3.0 — SBOM / Software Supply Chain

## Policy / Diretriz

Generate a machine-readable software bill of materials (SBOM) for each production release with external dependencies. Use SPDX JSON or CycloneDX JSON. Generate from the resolved dependencies and, where applicable, the actual packaged artifact or container image. Record release version, commit, scope, generator version and artifact digest where available. Do not manually enumerate dependencies with AI.

Gere um SBOM legível por máquina a cada release de produção com dependências externas. Use SPDX JSON ou CycloneDX JSON. Registre versão, commit, escopo, versão da ferramenta e digest do artefato quando disponível. Não gere inventários manualmente com IA.

| Level | Requirement |
|---|---|
| Lite | Optional for non-production changes; reuse valid evidence if dependencies and artifact are unchanged. |
| Standard | Generate and retain SBOM for production releases; scan vulnerabilities and review licenses. |
| Advanced | Also inventory deployable images/artifacts and review transitive dependencies and exceptions. |
| Critical | Also require provenance, integrity verification, documented human approval and applicable regulatory controls. |

## Verify → Deliver

1. Generate inventory using a deterministic tool (Syft, CycloneDX ecosystem tools or equivalent).
2. Scan using Grype, Trivy or equivalent; review licenses separately.
3. Record findings, applicability (VEX where appropriate), mitigation, owner and expiry of exceptions.
4. Block affected release scope for unresolved unacceptable risks or missing required evidence; do not treat every CVE as an automatic blocker.
5. Retain the SBOM alongside release evidence and regenerate when dependencies or packaged artifacts change. Never publish confidential inventories without approval.

An SBOM is not a vulnerability report, proof of security, or a replacement for architecture and requirements documentation. Never claim coverage or successful scans without evidence.

## Automation example

With Syft and Grype installed at approved, pinned versions:

```sh
syft dir:. -o cyclonedx-json=sbom.cdx.json
grype sbom:sbom.cdx.json --fail-on high
```

For a container release, replace the directory target with the actual image digest. Directory scans can miss runtime dependencies; validate scope. The example threshold is illustrative and must follow project risk policy. Keep tool versions pinned and verify installation integrity. Store outputs in restricted CI artifacts if needed.

A reusable GitHub Actions example is available at [kit/workflows/sbom.md](../kit/workflows/sbom.md).

References: [CycloneDX](https://cyclonedx.org/), [SPDX](https://spdx.dev/), [Syft](https://github.com/anchore/syft), [Grype](https://github.com/anchore/grype).
