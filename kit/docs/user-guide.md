# SPECTION Kit - Guia prático do desenvolvedor

## Para quem é?

Desenvolvedores, estudantes, arquitetos de software e equipes que constroem sistemas novos ou melhoram os existentes, com ou sem componentes de IA.

## Pré-requisitos

Python 3.10 ou mais recente, um terminal, Git e um editor ou assistente de código. A CLI usa só a biblioteca padrão do Python.

## Primeiro projeto

No repositório do SPECTION:

```bash
python kit/spection.py init app-exemplo --lang pt-BR
cd app-exemplo
```

Leia o `AGENTS.md`; preencha o `docs/product-brief.md` e o `docs/prd.md`. Não marque nada como Aprovado antes da revisão dos interessados.

Depois preencha o `docs/hld.md`, o `docs/lld.md` e um ou mais registros de decisão em `docs/adr/`. Para adicionar uma funcionalidade:

```bash
cd ..
python kit/spection.py feature app-exemplo login-da-conta
```

A funcionalidade tem `feature-spec.md`, `plan.md` e `tasks.md`. Ligue os IDs RF-### / RNF-### e critérios de aceitação explícitos.

## Como trabalhar com um assistente de IA

Entregue ao assistente o `AGENTS.md` local, o contexto aprovado do projeto e só a especificação e as skills relevantes. Peça que ele:

1. Reescreva os requisitos com as próprias palavras e aponte as dúvidas.
2. Produza um plano sem alterar sistemas de produção.
3. Faça uma implementação delimitada.
4. Rode as verificações disponíveis e informe comandos, saídas e falhas.
5. Peça revisão humana e documente os desvios.

Nunca cole credenciais, dados pessoais ou informações reguladas em um modelo, a menos que um contrato de tratamento de dados aprovado, controles de acesso e a política da organização permitam.

## Verificações

```bash
python kit/spection.py doctor app-exemplo
python kit/spection.py check app-exemplo
python -m unittest discover -s kit/tests -v
```

O `doctor` verifica os pré-requisitos estruturais. O `check` verifica a presença dos artefatos principais e se eles não estão vazios, **não** a correção do código, a conformidade com a OWASP nem a aceitação do produto.

## Aplicações existentes

Não sobrescreva o seu repositório. Rode o `init` em um diretório separado, revise os arquivos e copie seletivamente os documentos para a aplicação existente, preservando as convenções estabelecidas. As orientações de adoção para bases de código existentes vão crescer nas próximas versões.

## Pontos de aprovação humana

Antes de se comprometer com a arquitetura, de mudar o tratamento de dados sensíveis, de contratar infraestrutura cara, de dar permissões a ferramentas externas, de rodar migrações destrutivas de banco de dados e de implantar em produção.

## Exemplo

Um sistema de agendamentos pode começar com o RF-001 `O cliente pode solicitar um agendamento`; a FEAT-001 adiciona os critérios de aceitação, a TASK-001 implementa o endpoint e o TEST-001 valida os caminhos esperados e de erro. Não afirme sucesso sem um registro de execução.
