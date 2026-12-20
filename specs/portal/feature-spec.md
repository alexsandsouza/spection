# FEAT-PORTAL-001 - Portal de documentação

Status: Rascunho, implementação iniciada; aceite humano pendente.

## Product Brief
Os desenvolvedores precisam de uma porta de entrada clara para a documentação do SPECTION e para o Kit. MVP: portal estático, sem contas nem execução de IA.

## Requisitos
- RF-PORTAL-001: navegar até guias verificados do repositório.
- RF-PORTAL-002: filtrar os guias por palavra-chave.
- RF-PORTAL-003: copiar os comandos de início rápido e alternar o tema.
- RNF-PORTAL-001: layout responsivo, acesso por teclado, sem segredos nem rastreamento.

## HLD / LLD
Next.js App Router, exportação estática, busca no navegador sobre um catálogo local de guias, tokens de tema em CSS, links para o repositório. Sem API, banco de dados ou chamadas de modelo.

## ADR
Escolher Next.js estático + TypeScript para permitir expansão futura; contrapartida: manutenção de dependências e build em vez de HTML puro. Usar GitHub Pages no MVP; funcionalidades dinâmicas exigem outro modelo de hospedagem.

## Plano e tarefas
1. Construir a página inicial e o catálogo.
2. Verificar build, navegação por teclado, busca, links e layout no celular.
3. Revisar a segurança das dependências e publicar só depois da verificação.

## Evidências
Arquivos de implementação criados; build e aceite no navegador pendentes. Não se afirma site publicado.

## Redesenho 2.0
RF-PORTAL-004: navegação fixa e responsiva, interface traduzida e tema/idioma persistentes.
RF-PORTAL-005: fluxo interativo com detalhes de cada etapa e links para os manuais.
RF-PORTAL-006: seções de autor, IA responsável, exemplos e roadmap.
AC: etapas selecionáveis pelo teclado; layout no celular sem rolagem lateral; preferência de idioma persistente; links funcionando em /spection; movimento reduzido respeitado.
ADR: manter CSS e React em vez de adicionar um framework de interface, para minimizar dependências e preservar a exportação estática.
Plano de verificação: build, verificação de tipos, inspeção em celular e desktop, teste de navegação e controles. Resultados pendentes.

## Refinamento visual
Foram adicionados uma seção responsiva de boas-vindas, um início rápido da CLI ampliado, cartões de proposta de valor, uma autoavaliação interativa de prontidão da entrega, um rodapé agrupado e um layout de documentação refinado. Preservar os controles de consentimento e os links do autor. Aceitação: sem rolagem lateral em telas estreitas, controles acessíveis pelo teclado, retorno real ao copiar, lista atualizada sem transmissão pela rede e links válidos na exportação estática. Build e verificações no navegador pendentes para esta revisão.

## Idioma padrão
RF-PORTAL-008: o portal abre em português do Brasil por padrão; inglês e espanhol continuam disponíveis no seletor de idioma, e a escolha salva pela pessoa é respeitada.
