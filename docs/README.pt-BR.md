<div align="center">

<img src="../assets/brand/spection-banner.svg" alt="SPECTION - Framework de Engenharia de Software Guiada por IA" width="100%" />

# SPECTION
### Da ideia validada ao software verificável.

**Framework de código aberto para engenharia de software orientada por especificações, com apoio de IA e supervisão humana.**

[![Licença MIT](https://img.shields.io/badge/Licen%C3%A7a-MIT-6ee7f5?style=flat-square)](../LICENSE)
![Fundação v0.2](https://img.shields.io/badge/Vers%C3%A3o-v0.2%20foundation-8067ef?style=flat-square)
![Python 3.10+](https://img.shields.io/badge/CLI-Python%203.10%2B-3975ac?style=flat-square)

**[🌐 Site oficial](https://alexsandsouza.github.io/spection/)** · **[🚀 Começar](../kit/README.md)** · **[📘 Documentação](framework-guide.md)** · **[🇺🇸 English](../README.md)**

</div>

---

> **Especificar → Projetar → Construir → Verificar → Evoluir.**  
> A IA auxilia o desenvolvimento; pessoas continuam responsáveis pelas decisões, verificações e entregas.

O **SPECTION** integra **Spec-Driven Development (SDD)**, **Harness Engineering**, **Agent Skills**, documentação rastreável e critérios de qualidade revisados por pessoas. É independente de fornecedor, linguagem, IDE ou modelo de IA.

## Navegação

| Conhecer | Aprender | Construir | Responsabilidade |
|---|---|---|---|
| [Portal](https://alexsandsouza.github.io/spection/) | [Fundamentos](framework-guide.md) | [SPECTION Kit](../kit/README.md) | [Uso ético](ethical-use.md) |
| [Roadmap](roadmap.md) | [Manual prático](developer-guide.md) | [Exemplos](../examples/README.md) | [Segurança e privacidade](../kit/docs/security-ethics.md) |
| [English](../README.md) | [Glossário](../GLOSSARY.md) | [Agent Skills](../.agents/skills/) | [Licença e autoria](../COPYRIGHT.md) |

## Por que utilizar o SPECTION?

Gerar código não significa validar uma ideia, eliminar ambiguidades ou comprovar que um sistema funciona. O SPECTION conecta **problema, requisitos, decisões arquiteturais, tarefas, implementação e evidências**.

Os princípios são: **especificar antes de implementar; manter o controle humano; rastrear decisões e testes; não inventar resultados; proteger dados e segredos; preservar a independência tecnológica; e registrar decisões arquiteturais relevantes.**

## Proporcionalidade, evidências e entrega

Selecione o menor nível adequado por mudança: **Lite** (protótipos e ajustes reversíveis), **Standard** (funcionalidades comuns em produção, inclusive educação), **Advanced** (arquitetura, autenticação, migrações e integrações complexas) ou **Critical** (riscos materiais de segurança, privacidade, finanças, regulação ou irreversibilidade). Advanced permanece como escalonamento de compatibilidade; um projeto Standard pode conter mudanças Advanced ou Critical.

Classifique pendências como **BLOCKER** (risco material, critério não atendido, obrigação ou aprovação), **DEFERRED** (melhoria não bloqueante com responsável/gatilho) ou **NOT APPLICABLE** (justificativa). Reutilize evidências ainda válidas para escopo, versão, ambiente e risco. Não repita auditorias nem gere artefatos redundantes; use um registro existente quando suficiente. Defina critérios de encerramento antes de implementar e economize tokens com contexto e testes direcionados.

Migrações de dados reais exigem backup independente recuperável, recuperação verificada conforme risco, rollback/reconciliação e testes essenciais de ponta a ponta. RTO/RPO dependem do impacto e compromissos aplicáveis; simulações completas de desastre e monitoramento contínuo não são exigências universais. Não confunda restauração do banco com recuperação integral da aplicação. **GO** exige critérios bloqueantes atendidos e aprovação humana; **PILOT** exige escopo limitado, reversível, autorizado e seguro; caso contrário, **NO-GO**. Não dispense requisitos aprovados sem autorização responsável, obrigações legais ou proteções essenciais. Consulte [AGENTS.md](../AGENTS.md).

### Publicação incremental e isolamento de funcionalidades

**Entregue valor verificável sem bloquear a publicação inteira por funcionalidades independentes ainda não homologadas.** Avalie dependências e obtenha aprovação humana explícita para o escopo reduzido. Classifique a funcionalidade excluída como DEFERRED apenas para essa entrega, preservando critérios pendentes, responsável e gatilho de reativação. Um bloqueio que afeta o escopo mantido continua sendo BLOCKER.

Isole funcionalidades adiadas com feature flags desativadas por padrão em produção (falha segura) ou separação equivalente, incluindo servidor, API, rotas, tarefas, integrações e permissões aplicáveis. Ocultar um botão não basta. Preserve dados, direitos de acesso e funcionalidades anteriores; não use pagamentos fictícios, registros simulados ou certificados não oficiais em produção. Se não houver isolamento seguro comprovado, mantenha NO-GO para o escopo afetado.

Valide a configuração real com recursos desligados, dependências, testes de acesso negativo e fluxos essenciais de ponta a ponta. Reutilize evidências válidas e teste apenas o necessário. Preserve backup, migrações compatíveis, rollback, monitoramento e aprovações aplicáveis. Registre o escopo entregue, recursos desativados, evidências e condições de reativação no registro existente, sem novos artefatos obrigatórios. Reative somente após critérios pendentes, testes e aprovação aplicável.

Exemplo: publicar um portal acadêmico estável e adiar checkout e novos certificados oficiais, preservando assinaturas, certificados anteriores e acesso acadêmico com dados reais. Uma falha compartilhada de autenticação ou migração continua bloqueando a entrega afetada. Consulte [a política operacional](../AGENTS.md).

## As sete etapas

```mermaid
flowchart LR
    A["01 Descobrir<br/>Product Brief"] --> B["02 Especificar<br/>PRD + critérios"]
    B --> C["03 Projetar<br/>HLD + LLD + ADR"]
    C --> D["04 Planejar<br/>Specs + tarefas"]
    D --> E["05 Construir<br/>Código + testes"]
    E --> F{"06 Verificar<br/>Evidências + revisão"}
    F -->|Correções| B
    F -->|Aprovação humana| G["07 Publicar<br/>Monitorar + evoluir"]
    G -.->|Feedback| A
```

| Etapa | Objetivo | Entregável / critério |
|---|---|---|
| **01 Descobrir** | Compreender problema, usuários e objetivos | Product Brief validado |
| **02 Especificar** | Definir requisitos e critérios verificáveis | PRD, RF/RNF e critérios de aceitação |
| **03 Projetar** | Avaliar arquitetura, riscos e alternativas | HLD, LLD e ADRs revisados |
| **04 Planejar** | Organizar incrementos e dependências | Especificação, plano e tarefas |
| **05 Construir** | Implementar mudanças delimitadas | Código e testes revisáveis |
| **06 Verificar** | Executar testes e registrar evidências reais | Rastreabilidade e revisão de segurança |
| **07 Publicar** | Autorizar entrega, reversão e monitoramento | Release e aprovação humana |

O processo é **iterativo**, não uma sequência rígida. Alterações pequenas podem usar documentação enxuta; mudanças críticas exigem análise mais profunda.

## Comece em poucos comandos

**Pré-requisitos:** Git e Python 3.10 ou superior. Sem chave de API e sem serviço pago obrigatório.

```bash
git clone https://github.com/alexsandsouza/spection.git
cd spection
python kit/spection.py init minha-app
python kit/spection.py doctor minha-app
python kit/spection.py feature minha-app cadastro
python kit/spection.py check minha-app
```

O Kit gera e verifica **arquivos locais**. Ele **não** chama APIs de IA, não publica automaticamente o sistema e não substitui testes funcionais ou auditorias de segurança.

Use `python kit/spection.py devsecops meu-projeto` para gerar um workflow GitHub Actions com Gitleaks e auditoria opcional de dependências npm. O comando preserva workflows existentes. [Perfil SPECTION DevSecOps](../kit/workflows/devsecops.md)

### Da especificação ao código

1. Preencha o [Product Brief](product-brief.md) e o [PRD](prd.md).
2. Documente [HLD](hld.md), [LLD](lld.md) e [ADRs](adr/0001-template.md).
3. Utilize o [template de funcionalidade](../specs/_template/feature-spec.md).
4. Forneça [AGENTS.md](../AGENTS.md), documentos aprovados e [Agent Skills](../.agents/skills/) ao assistente de programação.
5. Solicite um plano antes do código; implemente mudanças pequenas e revisáveis.
6. Execute testes reais, registre evidências e obtenha aprovação humana antes da publicação.

Sites, aplicativos e SaaS seguem a [diretriz product-web-saas](../.agents/skills/product-web-saas/SKILL.md) (em inglês, como as demais skills): design system primeiro, linguagem simples, dinheiro em centavos, contrato entre front-end e back-end, sessão segura e verificação. Gere com `python kit/spection.py init meu-app --profile web-saas`. [Perfil](../kit/workflows/web-saas.md)

[Guia do Kit](../kit/docs/user-guide.md) · [Workflows](../kit/workflows/README.md) · [Arquitetura de referência](../kit/docs/architecture.md)

## Ecossistema SPECTION

```mermaid
flowchart TD
    F["Framework SPECTION<br/>Método + critérios"]
    K["SPECTION Kit<br/>CLI offline + templates"]
    A["Agent Skills + AGENTS.md"]
    D["Especificações + ADRs + rastreabilidade"]
    V["Testes + evidências + aprovação humana"]
    S["SPECTION Studio<br/>Planejado"]
    F --> K
    F --> A
    F --> D
    K --> D
    A --> D
    D --> V
    S -.->|Integração futura| K
```

**Disponíveis atualmente:** metodologia, documentação, portal, Kit Python, templates, workflows e Agent Skills. **Planejado:** SPECTION Studio, uma experiência interativa de aprendizagem e desenvolvimento. Não se trata de uma funcionalidade já publicada.

## Aprenda com exemplos

- [API de agendamentos](../examples/README.md#1-booking-api-conventional-software): requisitos, transações e concorrência.
- [Assistente de documentos com IA](../examples/README.md#2-ai-document-assistant): RAG, permissões e avaliação.
- [Aplicações existentes](../examples/README.md#3-existing-application): adoção incremental do SDD.

Consulte o [catálogo de exemplos](../examples/README.md) e o [manual de desenvolvimento](developer-guide.md).

## Biblioteca de documentação

| Material | Finalidade |
|---|---|
| [Guia do framework](framework-guide.md) | Ciclo de vida, papéis e qualidade |
| [Manual do desenvolvedor](developer-guide.md) | Exemplo prático e implementação |
| [SPECTION Kit](../kit/README.md) | Comandos, templates e verificações |
| [Arquitetura de IA](../kit/docs/architecture.md) | Modelos, agentes, RAG e gateway opcionais |
| [Desenvolvimento responsável](responsible-development.md) | Mercado, privacidade, ética e segurança |
| [Avaliação de modelos](../kit/docs/model-evaluation.md) | Qualidade, latência, custo e segurança |
| [Glossário](../GLOSSARY.md) | Termos técnicos |
| [Direitos autorais](../COPYRIGHT.md) | Licenciamento e atribuição |

## Estrutura do repositório

```text
spection/
├── .agents/skills/       # Instruções para agentes
├── .github/workflows/    # Automação
├── assets/brand/         # Identidade visual
├── docs/                 # Documentação e governança
├── examples/             # Exemplos práticos
├── kit/                  # CLI e workflows offline
├── prompts/              # Prompts guiados
├── site/                 # Portal Next.js
├── specs/_template/      # Templates de funcionalidades
└── AGENTS.md             # Orientações aos agentes
```

## Evolução do projeto

- **Base v0.2:** documentação, Kit offline, templates, exemplos e portal.
- **Experiência documental:** navegação bilíngue, diagramas e integração visual.
- **Studio (planejado):** tutorial interativo das sete etapas, começando por um portfólio.
- **Integrações futuras (propostas):** exportação de artefatos, rastreabilidade visual e integrações opcionais com IA e GitHub.

Acompanhe o [roadmap](roadmap.md). Itens planejados não são recursos disponíveis.

## Segurança, ética e limites

Não compartilhe segredos ou dados pessoais com modelos sem autorização e controles adequados. Revise permissões, dependências, acessibilidade, privacidade, riscos e impactos. Em sistemas com IA, avalie também qualidade, custo, latência, prompt injection e limites de ferramentas.

O SPECTION v0.2 é um **framework inicial com documentação, orientação para agentes e CLI offline**. O site público é um portal de documentação, não uma plataforma hospedada de construção de software. Verificações estruturais não comprovam conformidade, correção funcional ou segurança. Ganhos de produtividade devem ser medidos.

Leia [uso ético](ethical-use.md), [desenvolvimento responsável](responsible-development.md) e [segurança](../kit/docs/security-ethics.md).

## Contribuições

Sugestões e contribuições são bem-vindas. Consulte [CONTRIBUTING.md](../CONTRIBUTING.md). Envie mudanças pequenas, critérios de aceitação e evidências reproduzíveis.

## Autor, licença e atribuição

**Alexsand Farias de Souza** - professor universitário, desenvolvedor Full Stack e criador do SPECTION.

[Portfólio](https://alexsandsouza.github.io/) · [GitHub](https://github.com/alexsandsouza) · [LinkedIn](https://www.linkedin.com/in/alexsandfarias)

Copyright © 2026 Alexsand Farias de Souza. Distribuído sob a [Licença MIT](../LICENSE), que exige a preservação dos avisos de copyright e permissão. Consulte [COPYRIGHT.md](../COPYRIGHT.md) para informações sobre terceiros e atribuição.

O SPECTION é um projeto independente, inspirado em práticas consolidadas de engenharia de software e no GitHub Spec Kit. **Não é um produto oficial do GitHub nem uma implementação endossada.**

---

<div align="center">

**Desenvolva com intenção. Verifique com evidências. Evolua com responsabilidade.**

[Voltar ao início](#spection) · [English](../README.md) · [Site oficial](https://alexsandsouza.github.io/spection/)

</div>

## Execução adaptativa

Use [as regras adaptativas](../AGENTS.md): Inspecionar → Especificar → Implementar → Verificar → Entregar. Escolha Lite, Standard, Advanced ou Critical conforme o risco. Para iniciar apenas com os três arquivos essenciais, execute `python kit/spection.py init meu-app --lite` na raiz do repositório. O modo completo permanece disponível para fins acadêmicos e projetos existentes.

## SBOM e cadeia de suprimentos

Na verificação e entrega, gere automaticamente o inventário de componentes das releases de produção com dependências externas. Consulte a [diretriz SBOM](sbom.md) e o [exemplo de CI](../kit/workflows/sbom.md).

## Automation First

Automatize tarefas previsíveis com scripts e CI existentes; use IA para raciocínio e implementação. Carregue contexto e skills sob demanda, reutilize evidências e estado do projeto, e encerre ao atender os critérios de aceitação. Não crie relatórios ou dependências sem necessidade. Consulte [AGENTS.md](../AGENTS.md).
