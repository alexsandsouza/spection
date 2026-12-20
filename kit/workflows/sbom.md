# Automação de SBOM — GitHub Actions

Copie o exemplo abaixo para o `.github/workflows/sbom.yml` do projeto que vai usá-lo. Ele usa o grafo de dependências do GitHub para exportar SPDX JSON, não um inventário completo dos artefatos de execução. Ative antes o grafo de dependências. Para artefatos empacotados e imagens de contêiner, use o Syft, como descrito na [diretriz de SBOM](../../docs/sbom.md).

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

O grafo pode refletir a branch padrão, e não a versão marcada com a tag. Confira a correspondência antes de aceitá-lo como evidência da entrega; caso contrário, gere direto do build da tag. Este exemplo não faz varredura de vulnerabilidades nem aplica política de licenças. Adicione um verificador aprovado e os portões do projeto antes de usar em produção. Revise o acesso e a retenção dos artefatos. Valide o workflow no repositório que vai usá-lo antes de depender dele.
