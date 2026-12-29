# SPECTION Kit

**Kit aberto e independente de fornecedor para entregar software guiado por IA com responsabilidade.**

O SPECTION Kit é o complemento prático e executável do framework SPECTION. É uma implementação original, não um fork nem um substituto do GitHub Spec Kit.

## O que vem incluído

- Uma CLI mínima em Python, só com a biblioteca padrão (`kit/spection.py`)
- Modelos reutilizáveis de produto, arquitetura e funcionalidade, em português (`--lang pt-BR`) e inglês
- Descrições de fluxos guiados para projetos novos, funcionalidades, correções e entregas
- [Perfil DevSecOps](workflows/devsecops.md) opcional, com Gitleaks e npm audit
- Modelos de política para segurança, revisão ética e avaliação de IA
- O [perfil de experiência do produto](templates/pt-BR/docs/product-experience.md) para sites, sistemas web, apps e SaaS
- [Diagnóstico](workflows/diagnostic.md) somente leitura de projetos existentes
- Verificações do repositório e testes de unidade locais

## Início rápido

Requisitos: Python 3.10 ou mais recente. Não precisa de chave de API nem de serviço pago.

Clone este repositório e execute:

```bash
python kit/spection.py init meu-projeto --lang pt-BR
python kit/spection.py doctor meu-projeto
python kit/spection.py feature meu-projeto cadastro-de-usuario
python kit/spection.py check meu-projeto
```

Os comandos criam arquivos locais; nenhuma API de IA é chamada e nada é implantado. A CLI se recusa a sobrescrever arquivos existentes e rejeita nomes de caminho inseguros. Revise os modelos gerados antes de entregá-los a um agente de IA.

**Idioma:** `--lang pt-BR` gera todos os modelos em português (AGENTS.md, Product Brief, PRD, HLD, LLD, ADR, revisão de segurança, specs e perfil de experiência do produto). Sem a opção, os modelos saem em inglês (`--lang en`). Os comandos `feature`, `doctor` e `check` detectam o idioma do projeto sozinhos.

Rode `python kit/spection.py devsecops meu-projeto` para gerar o workflow de segurança do GitHub. Revise-o antes do commit. Veja o [perfil DevSecOps](workflows/devsecops.md) para workspaces npm e verificações adicionais.

Rode `python kit/spection.py diagnose meu-projeto --output relatorios/diag-01` para avaliar um projeto existente sem alterá-lo. Veja o [workflow de diagnóstico](workflows/diagnostic.md).

## AI Development Protocol (opcional)

Liste os 30 protocolos e gere instruções localmente:

```bash
python kit/spection.py protocol --lang pt-BR
python kit/spection.py protocol 01 --lang pt-BR
python kit/spection.py protocol AUTH --lang en
```

Também aceita `--lang es` e `--context-file contexto.md`. Não inclua segredos no contexto. O comando apenas imprime Markdown e não chama serviços, cria arquivos ou executa ações. Redirecione a saída para um novo arquivo se desejar. Confira o [guia](../docs/development-protocol.md) ou abra o [Prompt Studio](https://alexsandsouza.github.io/spection/protocols/).

## Fluxo

1. **Descobrir:** defina o problema, os usuários, os resultados e as exclusões.
2. **Especificar:** registre os requisitos RF/RNF e critérios de aceitação testáveis.
3. **Projetar:** rascunhe o HLD e o LLD, com ADRs para as escolhas.
4. **Planejar:** divida a funcionalidade em tarefas pequenas e rastreáveis.
5. **Construir:** desenvolva com um agente de IA limitado pelo AGENTS.md.
6. **Verificar:** execute os testes, revise a segurança e registre as evidências.
7. **Entregar:** obtenha aprovação humana, documente o rollback e monitore.

Em fluxos que chegam à produção, a revisão humana é obrigatória.

## Diferenças importantes

- **Framework SPECTION:** metodologia e documentação (`docs/` e `.agents/skills/` na raiz).
- **SPECTION Kit:** ferramentas de inicialização e validação, mais fluxos repetíveis (`kit/`).
- **GitHub Spec Kit:** projeto independente. O SPECTION não afirma compatibilidade com os comandos ou extensões do Spec Kit.

## Documentação

- [Guia do usuário](docs/user-guide.md)
- [Diagrama de arquitetura](docs/architecture.md)
- [Segurança, privacidade e ética](docs/security-ethics.md)
- [Catálogo de workflows](workflows/README.md)
- [Glossário](../GLOSSARY.md)

## Escopo

A versão 0.2 (fundação) é uma CLI offline com modelos. **Não** é uma aplicação web, um modelo de IA, uma auditoria de conformidade garantida nem um substituto da revisão segura de software.

## Modo leve

Rode `python kit/spection.py init meu-app --lite --lang pt-BR` na raiz do repositório para gerar só o AGENTS.md, o `.spection/spec.md` e o `.spection/state.md`. Os comandos `doctor` e `check` aceitam os dois perfis. Em projetos Lite, o comando `feature` cria uma única spec de funcionalidade. A estrutura completa continua sendo o padrão, por compatibilidade. Verificações estruturais não são testes funcionais.

