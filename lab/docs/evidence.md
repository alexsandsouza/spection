# Evidências de verificação

Execução local: `python -m unittest discover -s tests -v` em 10/11/2026. Cinco testes passaram na implementação inicial.

| Requisito | Teste | Resultado local |
|---|---|---|
| RF-001 | test_RF001_create | PASSOU |
| RF-002 | test_RF002_invalid | PASSOU |
| RF-003 | test_RF003_duplicate | PASSOU |
| RF-004 | test_RF004_list | PASSOU |
| RNF-001 | test_RNF001_sql | PASSOU |

O RNF-002 é uma restrição de projeto, não prova de que qualquer nome seja fictício. Aprovação humana, CI e publicação no portal continuam pendentes.
