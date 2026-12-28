# Diagnóstico: Coletar → Analisar → Classificar → Planejar → Comparar

Avalia um projeto existente sem alterá-lo. O comando recolhe evidências repetíveis; as pessoas e os agentes interpretam.

## 1. Coletar

```bash
python kit/spection.py diagnose ../meu-projeto --output relatorios/2027-01
```

Gera `diagnostico.md`, para ler, e `diagnostico.json`, para comparar. Não sobrescreve arquivos, não usa a internet e não executa código do projeto. Escolha uma pasta de saída fora do projeto analisado.

| Opção | Uso |
|---|---|
| `--terms nomes.txt` | Procura nomes ou termos privados, um por linha, com ou sem acento. O relatório mostra só a contagem |
| `--baseline anterior.json` | Mostra o que é novo, o que continua e o que não aparece mais |
| `--no-history` | Não procura no histórico do Git. Útil em repositórios grandes |
| `--fail-on alta` | Termina com código 2 se houver achado dessa gravidade ou maior. Útil no CI |

A lista de termos contém dados pessoais: guarde-a fora do repositório.

## 2. Analisar

Preencha a tabela de áreas com a skill [`diagnostic`](../../.agents/skills/diagnostic/SKILL.md). Rode testes, build e auditoria de dependências do projeto em uma cópia e só se você confiar no código. Cada conclusão precisa de arquivo, comando ou tela como evidência. Sem evidência, mantenha "Não verificado".

## 3. Classificar

| Gravidade | Significado | Proposta inicial |
|---|---|---|
| Alta | Pode expor dados, credenciais ou impedir o uso seguro | BLOQUEIO |
| Média | Aumenta o risco de falha ou dificulta a recuperação | ADIADO, com responsável e gatilho |
| Baixa | Torna a manutenção mais cara | ADIADO |

Uma pessoa confirma ou muda a classificação. Falso positivo vira NÃO SE APLICA, com o motivo.

## 4. Planejar

Ordene por gravidade e depois por esforço. Leve os itens aprovados para uma spec com `feature`, preservando o ID `DIAG-...` como origem. Limpar o histórico do Git, trocar credenciais e mexer em produção exigem backup e aprovação explícita.

## 5. Comparar

Repita o comando com `--baseline`. "Não aparece mais" não prova a correção: confira a evidência.

## Limites

O diagnóstico usa padrões de texto e pode errar para os dois lados. Não abre imagens, arquivos compactados nem arquivos acima de 1 MB. Não substitui teste de invasão, auditoria jurídica nem revisão de especialista.
