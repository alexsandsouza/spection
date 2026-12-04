# SPECTION DevSecOps

Use this optional profile on GitHub repositories that need repeatable supply-chain checks. Pick additional checks according to the risk of the change and retain evidence of the checks actually executed.

```bash
python kit/spection.py devsecops /path/to/project
python kit/spection.py devsecops /path/to/project --npm-dir . --npm-dir apps/web
```

Choose one command. The Kit creates `.github/workflows/devsecops.yml` locally and preserves an existing workflow. A root `package-lock.json` enables npm audit by default. Repeated `--npm-dir` options select explicit directories. Each directory needs a lockfile within the project. Review the generated workflow before committing it.

| When | Control | Evidence |
| --- | --- | --- |
| PR, push and manual CI | Gitleaks scans the source and available commit range. npm audit checks runtime dependencies in selected workspaces. | Redacted findings and CI status. High and critical npm advisories fail the job. |
| Security review | Semgrep for static checks and Trivy for dependencies and candidate images. | Reviewed, scoped findings with disposition and ownership. |
| Image delivery | Syft for SBOM and Cosign for signing and verifying the digest with an approved identity. | SBOM, digest, signature and verified signer. |
| Homologation | Passive OWASP ZAP analysis of authorized local or isolated test traffic using synthetic data. | Findings from the exercised flows. |

The Kit generates the Gitleaks and npm workflow. Run or configure the additional tools separately when the project needs them. Use read-only CI permissions for checks. Grant package-publishing and deployment credentials only to the jobs that need them.

If a real secret is found, revoke or rotate it first. Record the affected path, commit, scope and mitigation. Keep values out of logs, reports and issues.
