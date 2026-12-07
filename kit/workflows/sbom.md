# SBOM automation — GitHub Actions

Copy the following example into the consuming project's .github/workflows/sbom.yml. It uses the GitHub dependency graph to export SPDX JSON, not a complete runtime artifact inventory. Enable dependency graph first. For packaged artifacts and container images use Syft as described in [SBOM policy](../../docs/sbom.md).

```yaml
name: SBOM
on:
  workflow_dispatch:
  push:
    tags: ['v*']
permissions:
  contents: read
jobs:
  inventory:
    runs-on: ubuntu-latest
    steps:
      - name: Export dependency graph
        env:
          GH_TOKEN: ${{ github.token }}
        run: |
          gh api "repos/${{ github.repository }}/dependency-graph/sbom" --jq '.sbom' > sbom.spdx.json
          jq -e '.spdxVersion and (.packages | type == "array")' sbom.spdx.json
      - name: Retain inventory
        uses: actions/upload-artifact@ea165f8d65b6e75b540449e92b4886f43607fa02
        with:
          name: sbom-${{ github.sha }}
          path: sbom.spdx.json
          if-no-files-found: error
```

The graph may reflect the default branch rather than the tagged release. Verify correspondence before accepting it as release evidence; otherwise generate directly from the tagged build. This example does not scan vulnerabilities or enforce license policy. Add an approved scanner and project-specific gates before production use. Review artifact access and retention. Validate the workflow in the consuming repository before relying on it.
