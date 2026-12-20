# SPECTION 3.0 — SBOM / Cadeia de suprimentos de software

## Diretriz

Gere uma lista de materiais de software (SBOM) legível por máquina a cada entrega em produção que tenha dependências externas. Use SPDX JSON ou CycloneDX JSON. Gere a partir das dependências resolvidas e, quando aplicável, do artefato empacotado ou da imagem de contêiner real. Registre a versão da entrega, o commit, o escopo, a versão da ferramenta geradora e o digest do artefato quando disponível. Não liste dependências manualmente com IA.

| Nível | Exigência |
|---|---|
| Lite | Opcional para mudanças fora de produção; reaproveite evidências válidas se as dependências e o artefato não mudaram. |
| Standard | Gere e guarde o SBOM das entregas em produção; faça varredura de vulnerabilidades e revise as licenças. |
| Advanced | Também inventarie as imagens/artefatos implantáveis e revise as dependências transitivas e as exceções. |
| Critical | Também exija procedência, verificação de integridade, aprovação humana documentada e os controles regulatórios aplicáveis. |

## Verificar → Entregar

1. Gere o inventário com uma ferramenta determinística (Syft, ferramentas do ecossistema CycloneDX ou equivalente).
2. Faça a varredura com Grype, Trivy ou equivalente; revise as licenças à parte.
3. Registre os achados, a aplicabilidade (VEX quando apropriado), a mitigação, o responsável e o vencimento das exceções.
4. Bloqueie o escopo de entrega afetado quando houver riscos inaceitáveis não resolvidos ou faltar evidência exigida; não trate toda CVE como bloqueio automático.
5. Guarde o SBOM junto com as evidências da entrega e gere de novo quando as dependências ou os artefatos empacotados mudarem. Nunca publique inventários confidenciais sem aprovação.

O SBOM não é relatório de vulnerabilidades, prova de segurança nem substituto da documentação de arquitetura e requisitos. Nunca afirme cobertura ou varreduras bem-sucedidas sem evidência.

## Exemplo de automação

Com Syft e Grype instalados em versões aprovadas e fixas:

```sh
syft dir:. -o cyclonedx-json=sbom.cdx.json
grype sbom:sbom.cdx.json --fail-on high
```

Para uma entrega em contêiner, troque o diretório pelo digest real da imagem. A varredura de diretório pode deixar de fora dependências de execução; valide o escopo. O limite do exemplo é ilustrativo e deve seguir a política de risco do projeto. Mantenha as versões das ferramentas fixas e verifique a integridade da instalação. Se necessário, guarde os resultados como artefatos restritos da CI.

Um exemplo reutilizável de GitHub Actions está em [kit/workflows/sbom.md](../kit/workflows/sbom.md).

Referências: [CycloneDX](https://cyclonedx.org/), [SPDX](https://spdx.dev/), [Syft](https://github.com/anchore/syft), [Grype](https://github.com/anchore/grype).
