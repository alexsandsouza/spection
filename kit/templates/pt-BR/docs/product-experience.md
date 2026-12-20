# Perfil de experiência do produto: sites, sistemas web, apps e SaaS

Aplique este perfil a toda mudança que toque uma interface, um fluxo usado pelas pessoas ou o contrato por trás dele. Ele não cria documentos obrigatórios: registre as regras aplicáveis na spec da funcionalidade existente e aponte as evidências reais. Escolha o nível de risco por mudança, como no `AGENTS.md`; regras financeiras, de autenticação e de correção de dados são Advanced ou Critical por padrão.

## 1. Design system primeiro
| Regra | Evidência mínima |
| --- | --- |
| Tokens antes das telas: cores com significado (ex.: entrada, saída, a pagar, a receber, alerta, lembrete), superfícies em camadas, escala de fontes, espaços e cantos. Nenhuma cor fixa nos componentes. | Arquivo de tokens revisado; lint ou busca sem cores soltas no código das funcionalidades |
| Tema claro e escuro com valores próprios para cada token; no escuro, a profundidade vem da luminosidade, não de sombras. | Capturas de tela dos dois temas |
| Contraste WCAG AA medido na página renderizada. | Relatório automático de acessibilidade (ex.: axe) sem violações de contraste |
| A cor nunca é o único sinal: sempre acompanhada de ícone, sinal ou texto. | Revisão de status, selos e gráficos |
| Alinhamento: grades de colunas iguais, listas com colunas fixas, botões da mesma ação com a mesma largura, áreas de toque de pelo menos 44 px. | Capturas em 375, 1366 e 1920 px, sem rolagem lateral |
| Um shell compartilhado (cabeçalho, navegação agrupada com ícones) e componentes compartilhados para indicadores, seletores, campos, diálogos e estados vazios. | Componentes reaproveitados, não copiados |
| Telas novas começam de um protótipo visual aprovado, guardado com a spec. | Exportação do protótipo citada na spec |
| Um guia de padrão visual (uma página) é aprovado antes das primeiras telas e guardado com as specs: escala de fontes, cores da marca e da interface, cores com significado, espaços e cantos, regras de composição. Toda tela nova é conferida contra ele. | Exportação do guia citada no documento de design system; notas de revisão por tela |
| Escala de fontes fixa, usada em tudo. Valores de referência: título da página 22, título de cartão 19, rótulo 12 em maiúsculas, texto 15, texto de apoio 14, dado exibido 16, valor em lista 16, valor de cartão 24, valor de destaque 34–40, botão 15 com altura 44 (px). Cada projeto pode mudar os valores uma vez, no documento de design system, nunca tela a tela. | Documento de design system com a escala; nenhum tamanho de fonte avulso no código |
| Exibição de dinheiro: centavos em linha ("R$ 1.380,00") por padrão; centavos em expoente só nos valores de destaque com 28 px ou mais. A vírgula fica na linha de base, junto da parte inteira. Números tabulares em todos os valores. | Um único componente de dinheiro compartilhado; capturas de lista, cartão e destaque |
| Sinal e cor seguem o valor: zero em cinza neutro e sem sinal; positivo ou entrada em verde com "+"; negativo ou saída em vermelho com "−"; resultados (saldo, previsão) ganham a cor do seu sinal. | Testes de unidade para zero, positivo e negativo; capturas |
| A estrutura da página é sempre: cabeçalho padrão → barra de ações (seletores e filtros à esquerda, ação principal à direita) → faixa de indicadores quando fizer sentido → conteúdo em grade de colunas iguais. | Capturas de cada tela comparadas ao guia |
| Dado exibido versus campo editável: o dado exibido tem rótulo de 12 px em maiúsculas acima e valor de 16 px abaixo; campos editáveis usam o componente de campo compartilhado (rótulo na borda, altura 52). Nunca misture os dois estilos no mesmo cartão. | Revisão de cada formulário e tela de perfil |
| Menus de seção: ícone de 20 px, texto de 15 px, item com 46 px de altura, e só o item atual destacado. | Captura dos estados de foco e atual |
| Ocupe a tela com bom senso: em painéis e listas, blocos curtos podem ficar lado a lado; nada de cartão largo e quase vazio. O conteúdo tem largura máxima (referência 1240 px) e formulários têm largura de leitura (referência 720 px). | Capturas em 1366 e 1920 px |
| Telas de configuração (Minha conta, preferências, organização): uma seção por vez. Menu de seções à esquerda e só a seção escolhida à direita, cada uma com endereço próprio (ex.: /minha-conta/seguranca), para o Voltar do navegador e os links funcionarem. Nunca todas as seções empilhadas numa página só, nem uma janela ou aba nova para cada recurso. No celular, a primeira tela é a lista de seções e cada seção abre em tela cheia com "← Voltar". | Teste de navegação entre seções, Voltar do navegador e capturas em 375 e 1366 px |
| Ações sensíveis (trocar senha, exportar dados, excluir conta, encerrar acessos) abrem em diálogo próprio; a página mostra só a situação e o botão. Campos de confirmação não ficam soltos na página, onde o navegador os preenche sozinho. | Teste do diálogo e captura mostrando os campos vazios ao abrir |

## 2. Experiência do usuário
| Regra | Evidência mínima |
| --- | --- |
| Linguagem simples; nenhum termo interno na tela (API, endpoint, mock, flag, staging). | Revisão dos textos |
| Um nome para cada conceito, idêntico na navegação, nos títulos, nas mensagens, na ajuda e na busca. | Revisão dos textos; apelidos de busca para itens renomeados |
| O primeiro uso nunca trava: crie os dados que uma conta nova precisa (ex.: categorias padrão) e ensine o próximo passo nos estados vazios. | Teste de ponta a ponta em uma conta recém-criada |
| O progresso dos primeiros passos tem uma única fonte de verdade. | Teste comparando todos os lugares que mostram o progresso |
| No máximo um elemento flutuante, e ele nunca cobre o conteúdo. | Capturas em todas as larguras |
| Indicadores, cartões e fatias de gráfico que parecem clicáveis abrem a lista filtrada correspondente. | Teste de ponta a ponta para cada ligação |
| Confirme só ações de alto impacto (excluir, estornar, mudanças que recalculam o histórico); ações reversíveis oferecem Desfazer. Nunca anuncie uma ação que não está disponível. | Testes dos caminhos de confirmação e de desfazer |
| Dado faltante sempre tem saída: nunca mostre "Não informado" sem uma forma de preencher; esconda ações que ainda não existem em vez de mostrar botões desativados. O avatar usa as iniciais do nome da pessoa; sem nome, um ícone de pessoa (nunca letras do e-mail). | Revisão de textos e capturas dos estados de perfil vazio |
| Áreas padrão de SaaS quando aplicáveis: Minha conta (perfil, segurança, preferências, notificações, organizações e pessoas, plano, privacidade e dados), agenda/lembretes e histórico de alterações. | A spec diz quais áreas se aplicam |

## 3. Dados corretos
| Regra | Evidência mínima |
| --- | --- |
| Dinheiro é guardado e transferido em centavos inteiros (ou decimais exatos), nunca em ponto flutuante. | Revisão do contrato e do esquema |
| Campos de dinheiro seguem o padrão do usuário (pt-BR: ponto = milhar, vírgula = decimais), mostram uma confirmação formatada, perguntam antes de adivinhar um formato ambíguo e nunca usam parseFloat/Number sobre texto formatado. | Testes de unidade do parser; teste de ponta a ponta digitando "1.380" |
| Séries no tempo respeitam a data de início de cada registro (nenhum saldo antes de a conta existir) e um fuso horário definido. | Teste com um registro criado no meio do período |
| As pessoas sempre conseguem corrigir seus dados: editar com controle de concorrência otimista (ETag), excluir para uma lixeira restaurável, estornar registros liquidados em vez de editá-los. | Testes de API e de interface para cada caminho |
| Trilha de auditoria só de acréscimo: quem, quando, antes, depois e origem (usuário, importação, recorrência, sistema). Cada pessoa vê o próprio histórico. | Testes de auditoria; histórico visível na interface |
| Privacidade: retenção e acesso aos logs definidos; exportação e exclusão da conta disponíveis; revisão qualificada de LGPD/privacidade. | Registro da revisão |

## 4. Contrato entre front-end e back-end
| Regra | Evidência mínima |
| --- | --- |
| Um arquivo de contratos é a única fonte de verdade, com o status de cada endpoint (pronto, em homologação, pendente) e a data. | Arquivo de contratos atualizado na mesma mudança |
| O front-end nunca depende de um back-end que não está no ar: capacidades novas saem desligadas por configuração até o contrato ficar pronto. | O app funciona com o back-end implantado no momento |
| Dados fictícios são sempre identificados, nunca misturados com dados reais e nunca simulam que uma ação deu certo. | Revisão dos dados simulados e dos avisos |
| Cada agente tem um papel (ex.: front-end, back-end), sua própria pasta de trabalho (worktree) e suas branches, e não mexe na área do outro; a passagem de trabalho é feita pelo arquivo de contratos ou pelo `.spection/state.md`. | Registro das branches e da passagem de trabalho |

## 5. Sessão e segurança
| Regra | Evidência mínima |
| --- | --- |
| Token de acesso só em memória; token de renovação em cookie httpOnly, Secure e SameSite, com rotação e proteção contra CSRF; recarregar a página mantém a sessão. | Teste de recarga no ambiente local real |
| Limites de requisição devolvem uma mensagem clara com o tempo de espera (Retry-After). | Teste negativo |
| Nenhum segredo, senha ou backup de banco no repositório; pastas locais e `.env*` ignorados. | Varredura de segredos e revisão do `.gitignore` |

## 6. Qualidade e verificação
| Regra | Evidência mínima |
| --- | --- |
| Um roteiro de testes por entrega (funcionalidade, passos, resultado esperado, status, observação), executado antes da entrega. | Planilha de testes preenchida e citada no registro de entrega |
| Testes de unidade e de ponta a ponta; regressão visual nos dois temas em 375, 1366 e 1920 px. | Resultados da CI |
| Desempenho medido com protocolo fixo e documentado: LCP < 2,5 s, INP < 200 ms, CLS < 0,1, mediana de várias execuções, fora da suíte que bloqueia PRs. | Arquivo do protocolo e resultados medidos |
| Antes de uma fase ser considerada concluída, pelo menos cinco usuários reais fazem as tarefas principais sem ajuda. | Anotações das sessões e problemas encontrados |

## 7. Trabalho com agentes
- Spec antes do código; aprovação humana antes de implementar, fazer merge ou implantar.
- Uma conversa por tarefa ou spec, com escopo fechado: relate o que estiver fora dele em vez de fazer.
- Um comando documentado para iniciar e parar o ambiente local.
- Fila de pull requests curta; faça o merge na ordem documentada em vez de empilhar branches.
- Toda tarefa termina com um relatório curto: o que mudou, evidências reais, limitações e pendências.
