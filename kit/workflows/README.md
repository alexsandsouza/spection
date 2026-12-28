# Catálogo de workflows do SPECTION

Workflows independentes e combináveis. Escolha o ponto de entrada pela tarefa real.

| Workflow | Condição de entrada | Entregáveis | Condição de saída |
|---|---|---|---|
| [Projeto novo](new-project.md) | Um problema precisa ser validado | Brief, PRD, HLD, ADR, LLD | Specs revisadas |
| [Funcionalidade nova](new-feature.md) | RF ou RNF aprovado | Spec da funcionalidade, plano, tarefas, testes | Evidências + aprovação humana |
| [Correção de bug](bug-fix.md) | Incidente reproduzível | Reprodução, causa raiz, correção mínima | Teste de regressão e revisão |
| [Integração com IA](ai-integration.md) | Necessidade justificada de IA | Opções de modelo e dados, avaliações, modelo de ameaças | Piloto seguro e decisão go/no-go |
| [Diagnóstico](diagnostic.md) | Projeto existente precisa de avaliação | Relatório com evidências, plano e comparação | Achados triados por uma pessoa |
| [Entrega](release.md) | Implementação revisada | Evidências, registro de mudanças, rollback | Aprovação explícita da entrega |
| [DevSecOps](devsecops.md) | O repositório precisa de verificações de segurança repetíveis | Workflow do GitHub Actions e orientação de revisão | Achados triados antes da entrega |
| [Prontidão para SaaS](saas.md) | Aplicação comercial | Evidências de aceitação aplicáveis | Portões do escopo aprovados |
| [Experiência do produto](../templates/pt-BR/docs/product-experience.md) | Site, sistema web, app ou interface SaaS | Regras aplicáveis e evidências na spec da funcionalidade | Verificações do perfil aprovadas |
| [Passagem entre agentes](handoff.md) | Trabalho em várias sessões | Ponto de controle do estado existente | O próximo agente reconcilia o estado |

O resultado de um agente nunca dispensa a aprovação humana.
