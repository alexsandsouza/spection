<div align="center">

<img src="assets/brand/spection-banner.svg" alt="SPECTION - Framework de Engenharia de Software Guiada por IA" width="100%" />

# SPECTION
### Da ideia validada ao software verificável.

**Framework de código aberto e independente de fornecedor para engenharia de software orientada por especificações e apoiada por IA.**

[![Licença MIT](https://img.shields.io/badge/Licen%C3%A7a-MIT-6ee7f5?style=flat-square)](LICENSE)
![Metodologia](https://img.shields.io/badge/Metodologia-Automation%20First-8067ef?style=flat-square)
![Python](https://img.shields.io/badge/CLI-Python%203.10%2B-3975ac?style=flat-square)
![Offline](https://img.shields.io/badge/Kit-offline-18334d?style=flat-square)

**[🌐 Site](https://alexsandsouza.github.io/spection/)** · **[Prompt Studio](https://alexsandsouza.github.io/spection/protocols/)** · **[🚀 Começar](kit/README.md)** · **[📘 Documentação](docs/framework-guide.md)**

</div>

---

> **Especificar → Projetar → Construir → Verificar → Evoluir.**  
> A IA acelera o trabalho; as pessoas continuam responsáveis pelas decisões, pela verificação e pela entrega.

O SPECTION une **Desenvolvimento Orientado por Especificações (SDD)**, **Harness Engineering**, **Agent Skills** reutilizáveis, artefatos rastreáveis e portões de qualidade revisados por pessoas. Atende tanto software convencional quanto aplicações com IA, sem prender a equipe a um modelo, editor ou linguagem.

### Navegue pelo SPECTION

| Explorar | Aprender | Construir | Confiar |
|:--|:--|:--|:--|
| [Portal oficial](https://alexsandsouza.github.io/spection/) | [Conceitos do framework](docs/framework-guide.md) | [SPECTION Kit](kit/README.md) | [IA responsável](docs/ethical-use.md) |
| [Roadmap](docs/roadmap.md) | [Manual do desenvolvedor](docs/developer-guide.md) | [Exemplos práticos](examples/README.md) | [Perfil DevSecOps](kit/workflows/devsecops.md) |
| [Glossário](GLOSSARY.md) | [Agent Skills](.agents/skills/) | [Perfil de experiência do produto](kit/templates/pt-BR/docs/product-experience.md) | [Licença e atribuição](COPYRIGHT.md) |

## Por que o SPECTION?

Gerar código não valida uma ideia de produto, não esclarece requisitos ambíguos e não prova que o software funciona. O SPECTION dá à equipe um caminho repetível de **problema → especificação → arquitetura → implementação → evidência**.

- **Especificação primeiro:** defina o problema, os resultados mensuráveis e os critérios de aceitação testáveis antes de programar.
- **Controle humano:** exija aprovação para decisões importantes, ações destrutivas e entrega em produção.
- **Rastreabilidade:** ligue requisitos, decisões, tarefas, testes e evidências reais.
- **Nenhuma verificação inventada:** nunca afirme que um teste passou sem executá-lo.
- **Segurança e privacidade desde o projeto:** mantenha segredos e dados sensíveis fora dos commits e de contextos de modelo não aprovados.
- **Independência de fornecedor:** use os agentes, linguagens, IDEs e ambientes de implantação que forem compatíveis.
- **Mudanças revisáveis:** registre as escolhas de projeto relevantes em ADRs.

## Execução adaptativa (SPECTION 3.0 — Automation First)

Automatize o trabalho previsível com os scripts e a CI que já existem; use a IA para raciocínio e implementação. Carregue só as skills e o contexto relevantes, reaproveite o estado e as evidências do projeto e pare quando os critérios de entrega forem aceitos. Meça a eficiência com a telemetria disponível, sem relatórios obrigatórios.

**Inspecionar → Especificar → Implementar → Verificar → Entregar.** Comece pela menor especificação suficiente (MSS): objetivo, escopo, impacto, critérios de aceitação e condições de conclusão. Escolha Lite, Standard, Advanced ou Critical conforme o risco e a complexidade. Reaproveite documentos existentes; crie artefatos novos só quando houver justificativa. Veja as [regras dos agentes](AGENTS.md) para os níveis, a seleção de contexto e as regras de parada. O modelo de sete etapas abaixo continua disponível para trabalhos acadêmicos e de ciclo completo. Esta atualização de metodologia não muda, por si só, a versão da CLI nem do painel.

### Entrega proporcional ao risco

Reaproveite evidências válidas, separe bloqueios de melhorias adiadas e pare quando os critérios de aceitação combinados passarem. Standard é o nível normal de funcionalidades em produção; Advanced e Critical são níveis de escalonamento para mudanças de maior risco. As decisões GO, PILOT e NO-GO se limitam ao risco real e às aprovações exigidas. Backup, rollback e proteções de privacidade continuam obrigatórios onde se aplicam. Veja a [diretriz operacional](AGENTS.md#entrega-e-salvaguardas) e o [guia do framework](docs/framework-guide.md).

**Entrega incremental:** não bloqueie uma entrega inteira só porque uma funcionalidade independente não está pronta. Com aprovação explícita, entregue o escopo verificado e isole com segurança as funcionalidades adiadas, usando flags desligadas em produção ou controles equivalentes. Bloqueios compartilhados, integridade dos dados reais, segurança, rollback e obrigações aplicáveis continuam condicionando a entrega. Veja [entrega incremental e isolamento de funcionalidades](docs/framework-guide.md#entrega-incremental-e-isolamento-de-funcionalidades).

## Prontidão comercial (candidata 3.1)

[Controles para SaaS](kit/workflows/saas.md) e [passagem de trabalho entre agentes](kit/workflows/handoff.md), ambos opcionais, ampliam o Automation First sem dependências extras. O [perfil de experiência do produto](kit/templates/pt-BR/docs/product-experience.md) vale para todo site, sistema web, app e interface SaaS: design system primeiro, guia de padrão visual, linguagem simples, dinheiro e datas corretos, correções auditáveis e verificação real. A CLI usa o modelo canônico de regras dos agentes e gera os modelos em português com `--lang pt-BR`. O piloto comercial e as medições de eficiência entre agentes continuam pendentes; isto não é uma certificação de segurança.

## AI Development Protocol — Prompt Studio

**30 protocolos de engenharia em português, inglês e espanhol**, integrados ao SPECTION sem substituir a menor especificação suficiente (MSS). O catálogo cobre descoberta, design, arquitetura, governança, implementação, qualidade, entrega e evolução. Escolha somente os protocolos aplicáveis ao risco da mudança.

- [**Abrir Prompt Studio**](https://alexsandsouza.github.io/spection/protocols/): procure por fase ou tarefa, contextualize e copie/baixe instruções de desenvolvimento.
- [Guia dos protocolos](docs/development-protocol.md): mapeamento de artefatos, perfis Lite/Professional/Enterprise, seis Quality Gates e coordenação entre agentes.
- [Catálogo fonte](kit/protocols/catalog.json): IDs estáveis, entradas e entregáveis.
- CLI offline: `python kit/spection.py protocol --lang pt-BR` e `python kit/spection.py protocol 01 --lang pt-BR`.

O registro de portões é manual e exige evidências e revisão humana; não é uma auditoria independente nem aprovação de produção. O Studio não executa agentes nem transmite o contexto do projeto.

## As sete etapas

```mermaid
flowchart LR
    A["01 Descobrir<br/>Product Brief"] --> B["02 Especificar<br/>PRD + aceitação"]
    B --> C["03 Projetar<br/>HLD + LLD + ADR"]
    C --> D["04 Planejar<br/>Spec da funcionalidade + tarefas"]
    D --> E["05 Construir<br/>Código + testes"]
    E --> F{"06 Verificar<br/>Evidências + revisão"}
    F -->|Ajustes necessários| B
    F -->|Aprovação humana| G["07 Entregar<br/>Monitorar + evoluir"]
    G -.->|Retorno| A
```

| Etapa | Pergunta-chave | Artefato / portão de qualidade |
|---|---|---|
| **01 Descobrir** | Qual problema importa, e para quem? | Product Brief; problema e escopo validados |
| **02 Especificar** | O que o sistema precisa fazer? | PRD; RF/RNF testáveis e critérios de aceitação |
| **03 Projetar** | Como vamos projetar com responsabilidade? | HLD, LLD, ADRs; alternativas revisadas |
| **04 Planejar** | O que implementar em seguida? | Spec da funcionalidade, plano e tarefas delimitadas |
| **05 Construir** | A implementação segue a spec aprovada? | Código, testes e mudanças revisáveis |
| **06 Verificar** | Que evidência demonstra que está correto? | Resultados reais de testes, rastreabilidade, revisão de segurança |
| **07 Entregar** | A entrega está aprovada e é reversível? | Notas de versão, rollback, monitoramento, aprovação humana |

O fluxo é **iterativo, não uma cascata obrigatória**. Mudanças pequenas usam documentação leve; mudanças de maior risco exigem revisão mais profunda.

## Comece em poucos comandos (offline, sem chave de API)

**Requisitos:** Git e Python 3.10 ou mais recente.

```bash
git clone https://github.com/alexsandsouza/spection.git
cd spection
python kit/spection.py init meu-app --lang pt-BR
python kit/spection.py doctor meu-app
python kit/spection.py feature meu-app login-da-conta
python kit/spection.py check meu-app
```

A CLI cria e verifica **somente arquivos locais**. Ela **não** chama APIs de IA, não executa os testes funcionais do seu projeto e não faz implantação. As verificações são estruturais e não substituem revisões de segurança especializadas.

Para projetos no GitHub, `python kit/spection.py devsecops meu-app` gera um workflow opcional com Gitleaks e npm audit. [SPECTION DevSecOps](kit/workflows/devsecops.md)

Para avaliar um projeto existente sem alterá-lo, use `python kit/spection.py diagnose meu-app --output relatorios/diag-01`. [Diagnóstico](kit/workflows/diagnostic.md)

### Implementação guiada com IA

1. Preencha o [Product Brief](docs/product-brief.md) e o [PRD](docs/prd.md).
2. Registre o [HLD](docs/hld.md), o [LLD](docs/lld.md) e os [ADRs](docs/adr/0001-template.md).
3. Copie o [modelo de spec de funcionalidade](specs/_template/feature-spec.md) para uma pasta numerada da funcionalidade.
4. Entregue ao seu assistente de código o [AGENTS.md](AGENTS.md), as specs aprovadas e as [Agent Skills](.agents/skills/) relevantes.
5. Peça um plano delimitado antes da implementação; revise as mudanças aos poucos.
6. Execute testes reais, guarde as evidências e obtenha aprovação humana antes da entrega.

**[Guia do usuário do Kit](kit/docs/user-guide.md)** · **[Workflows](kit/workflows/README.md)** · **[Arquitetura de referência](kit/docs/architecture.md)**

## O ecossistema SPECTION

```mermaid
flowchart TD
    F["Framework SPECTION<br/>Método + portões de qualidade"]
    K["SPECTION Kit<br/>CLI Python offline + modelos"]
    S["Agent Skills + AGENTS.md<br/>Orientação delimitada para IA"]
    D["Specs + ADRs + rastreabilidade<br/>Artefatos de engenharia versionados"]
    V["Testes + revisão humana<br/>Evidências e decisões de entrega"]
    P["Prompt Studio<br/>30 protocolos e Quality Gates"]
    F --> K
    F --> S
    F --> D
    K --> D
    S --> D
    D --> V
    P -.->|Integração futura| K
```

| Componente | O que existe hoje |
|---|---|
| **Framework** | Metodologia, ciclo de vida, modelos e portões de qualidade |
| **Kit** | CLI Python local, estrutura inicial, verificações estruturais e workflows |
| **Agent Skills** | Orientações reutilizáveis para assistentes de código com IA |
| **Portal de documentação** | Site público e guias |
| **Prompt Studio** | Catálogo trilíngue, filtros, cópia/exportação e registro manual de Quality Gates |

## Aprenda construindo

| Trilha | Foco | Começar |
|---|---|---|
| **API de agendamentos** | Requisitos, transações e concorrência | [Aplicação convencional](examples/README.md#1-api-de-agendamentos-software-convencional) |
| **Assistente de documentos com IA** | RAG, permissões e avaliação de modelos | [Aplicação com IA](examples/README.md#2-assistente-de-documentos-com-ia) |
| **Aplicação existente** | Adoção gradual de SDD sem reescrever | [Workflow para sistemas existentes](examples/README.md#3-aplicação-existente) |

Explore o [catálogo de exemplos](examples/README.md) e o [guia prático do desenvolvedor](docs/developer-guide.md).

## Biblioteca de documentação

| Recurso | Finalidade |
|---|---|
| [Guia do framework](docs/framework-guide.md) | Ciclo de vida, papéis, harness engineering e portões |
| [Manual do desenvolvedor](docs/developer-guide.md) | Implementação prática e produtividade |
| [Kit](kit/README.md) | Comandos, modelos e verificações locais |
| [Arquitetura de IA de referência](kit/docs/architecture.md) | Modelos, agentes, RAG e gateways opcionais |
| [Desenvolvimento responsável](docs/responsible-development.md) | Alinhamento com o mercado, segurança, ética e privacidade |
| [Avaliação de modelos](kit/docs/model-evaluation.md) | Qualidade, latência, custo e segurança |
| [Perfil de experiência do produto](kit/templates/pt-BR/docs/product-experience.md) | Regras para sites, sistemas web, apps e SaaS |

## Estrutura do repositório

```text
spection/
├── .agents/skills/       # Instruções reutilizáveis para agentes de IA
├── .github/workflows/    # Automação do repositório
├── assets/brand/         # Identidade visual
├── docs/                 # Produto, arquitetura e governança
├── examples/             # Trilhas de aprendizado
├── kit/                  # CLI offline, workflows e verificações
├── prompts/              # Prompts guiados
├── site/                 # Portal de documentação em Next.js
├── specs/_template/      # Specs de funcionalidade, planos e tarefas
├── AGENTS.md             # Regras de operação dos agentes
└── README.md             # Visão geral do projeto
```

## Roadmap

- **Fundação (v0.2):** documentação, CLI offline, modelos, exemplos e portal.
- **Experiência da documentação:** navegação em vários idiomas, diagramas mais claros e introdução visual.
- **Prompt Studio:** catálogo interativo de 30 protocolos, integrado ao Builder e ao painel; próximo passo: validação empírica e integração opcional de evidências.
- **Integrações futuras (propostas):** conexões opcionais com agentes de IA e GitHub, sujeitas a arquitetura, segurança e aprovação.

Acompanhe o trabalho proposto no [roadmap](docs/roadmap.md). Um item do roadmap não é uma funcionalidade entregue.

## Engenharia responsável

O SPECTION prioriza responsabilidade humana, acessibilidade, privacidade, segurança, equidade, transparência e propriedade intelectual. Avalie os danos previsíveis, aplique o menor privilégio e meça os resultados reais. **Resposta de IA é rascunho até ser verificada.**

Leia o [guia de uso ético](docs/ethical-use.md), o [desenvolvimento responsável](docs/responsible-development.md) e as [orientações de segurança](kit/docs/security-ethics.md).

### Escopo e limitações

O SPECTION é um **framework com documentação, orientação para agentes, CLI offline, Project Builder, painel de engenharia e Prompt Studio**. O site público oferece ferramentas de especificação e gestão local, **não uma plataforma hospedada de execução de código ou agentes**. Verificações de Markdown não comprovam correção funcional, conformidade nem certificação de segurança. Ganhos de produtividade devem ser medidos, não presumidos.

## Contribua

Contribuições, exemplos e críticas construtivas são bem-vindos. Leia o [CONTRIBUTING.md](CONTRIBUTING.md) e envie mudanças focadas, com critérios de aceitação e evidências reproduzíveis.

## Autor, licença e atribuição

**Alexsand Farias de Souza** - professor universitário, desenvolvedor Full Stack e criador do SPECTION.

[Portfólio](https://alexsandsouza.github.io/) · [GitHub](https://github.com/alexsandsouza) · [LinkedIn](https://www.linkedin.com/in/alexsandfarias)

Copyright © 2026 Alexsand Farias de Souza. Licenciado sob a [MIT](LICENSE); mantenha os avisos de direitos autorais e de permissão ao reutilizar o projeto. Veja o [COPYRIGHT.md](COPYRIGHT.md) para atribuição, conteúdo produzido com apoio de IA e orientações sobre terceiros.

O SPECTION é um projeto independente, inspirado em práticas consolidadas de engenharia de software e no GitHub Spec Kit. **Não é um produto oficial do GitHub nem uma implementação endossada por ele.**

## SPECTION Academic Lab

Conheça o [Academic Lab](https://github.com/alexsandsouza/spection-academic-lab), um projeto demonstrativo com a primeira funcionalidade documentada e evidências reais de testes locais. O repositório independente está publicado; a pasta original do laboratório é mantida como base histórica. [Projeto ao vivo](https://alexsandsouza.github.io/spection/#live-project).

## Painel de Engenharia 2.2

[Abra o painel](https://alexsandsouza.github.io/spection/dashboard/) para importar um ZIP do Builder, gerenciar vários projetos com IDs estáveis, revisar requisitos, mover tarefas no Kanban, ver diagramas de arquitetura centralizados e com zoom, registrar evidências manuais e exportar snapshots JSON nomeados. [Especificação SDD](specs/portal/engineering-dashboard.md). Por padrão os dados ficam só na sessão; o armazenamento no navegador é opcional e pode ser revogado. Exporte o JSON antes de sair. A versão 2.2 melhora o ajuste e a ampliação dos diagramas Mermaid e troca os avisos de projeto desatualizado por avisos traduzidos que podem ser fechados.

## Cadeia de suprimentos de software (SBOM)

O SPECTION 3.0 exige evidência automatizada de SBOM para entregas em produção com dependências externas, proporcional ao risco. Veja a [diretriz de SBOM](docs/sbom.md) e o [exemplo de CI](kit/workflows/sbom.md).

---

<div align="center">

**Construa com intenção. Verifique com evidências. Evolua com responsabilidade.**

[Voltar ao topo](#spection) · [Site oficial](https://alexsandsouza.github.io/spection/)

</div>

