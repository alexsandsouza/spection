# Registro de mudanças do SPECTION Kit

## Próxima versão

- Correção: o bloco Mermaid do HLD em inglês, criado pelo `init`, saía com barras invertidas e não virava diagrama. O aviso `SyntaxWarning` do Python também deixou de aparecer.
- `diagnose`: menos falsos positivos na busca por HTML sem tratamento.
- Repositório: lint de Python com Ruff no CI e `package-lock.json` no portal, instalado com `npm ci`.
- Novo comando `diagnose PROJETO --output PASTA`: diagnóstico somente leitura, com achados, evidências, itens não verificados, plano e comparação com o anterior. Procura segredos e dados pessoais também no histórico do Git, sem mostrar os valores. Acompanha a skill `diagnostic` e o workflow de diagnóstico.
- Perfil de experiência do produto: telas de configuração mostram uma seção por vez, com endereço próprio e lista de seções no celular; ações sensíveis em diálogo próprio; largura de leitura para formulários. Substitui a regra de seções lado a lado em duas colunas.
- Repositório traduzido para o português do Brasil: README, regras dos agentes, guias, skills, workflows, prompts, specs e documentação do Kit.
- `init --lang pt-BR` gera todos os modelos em português (AGENTS.md, Product Brief, PRD, HLD, LLD, ADR, revisão de segurança, specs e perfil de experiência do produto), nos perfis completo e Lite. Sem a opção, os modelos continuam em inglês (`--lang en`). `feature`, `doctor` e `check` detectam o idioma do projeto e respondem nele.
- Perfil de experiência do produto (`docs/product-experience.md`) incluído nos projetos completos do `init`, com a skill `product-experience`: design system primeiro, experiência do usuário, dados corretos, contrato entre front-end e back-end, sessão segura e verificação para sites, sistemas web, apps e SaaS.
- Perfil de experiência do produto: guia de padrão visual, escala de fontes fixa, regra de exibição de dinheiro (centavos em linha; em expoente só nos destaques de 28 px ou mais), cores de sinal e de zero, estrutura da página, dado exibido versus campo editável, menus de seção, ocupação da tela e regras de perfil sem dados.
- Novo comando `devsecops PROJETO`, que cria verificações no GitHub Actions com Gitleaks e auditoria npm opcional por workspace.

## v0.2 fundação

- CLI offline em Python, só com a biblioteca padrão: `init`, `feature`, `doctor`, `check`.
- Modelos SDD, guias de workflow e documentação de segurança e ética.
- Testes de unidade e workflow de testes no GitHub Actions.

Escopo: estrutura inicial e verificações básicas de documentação; não é orquestração de IA, geração automática de código nem implantação em produção.
