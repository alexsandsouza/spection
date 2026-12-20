# FEAT-PORTAL-008 - Painel de Engenharia

## Product Brief
Ligar os rascunhos de artefatos do Builder a um espaço de engenharia editável. Público: desenvolvedores e estudantes. Sucesso: importar o ZIP do Builder, gerenciar requisitos e tarefas, examinar a arquitetura, registrar a rastreabilidade e exportar um snapshot do projeto. Sem backend, inferência de IA ou aprovação autônoma de entrega.

## PRD e aceitação
| ID | Requisito | Aceitação |
|---|---|---|
| RF-DASH-001 | Importar o ZIP do Builder | Reconhecer os caminhos Markdown fixos; recusar arquivos sem PRD ou grandes demais |
| RF-DASH-002 | Requisitos | Editar o texto e o status de revisão; IDs estáveis |
| RF-DASH-003 | Kanban | Mover tarefas entre A fazer, Fazendo e Feito |
| RF-DASH-004 | Arquitetura | Ler HLD, LLD e ADR como texto simples |
| RF-DASH-005 | Rastreabilidade | Ligar um requisito a uma tarefa e a um teste/evidência |
| RF-DASH-006 | Portões de qualidade | Mostrar lacunas de evidência; sem aprovação automática |
| RF-DASH-007 | Evidências | Registrar evidências manuais e distinguir afirmações não verificadas |
| RF-DASH-008 | Exportação | Importar/exportar snapshot JSON com validação |

## HLD
Interface no navegador -> estado local do espaço de trabalho -> adaptador ZIP / adaptador JSON. Sem transmissão externa nem persistência. Fronteira de confiança: os arquivos importados não são confiáveis e são exibidos como texto. Limitar o tamanho do arquivo e do texto descompactado; nunca extrair para o sistema de arquivos.

## LLD
Espaço de trabalho: título, documentos, requisitos, tarefas, evidências. Caminhos fixos e IDs estáveis; contagens derivadas do estado. O parser do ZIP reconhece as linhas RF/RNF e TASK do Builder. A importação de JSON valida o esquema e os limites. Status do Kanban: todo/doing/done; requisito: draft/reviewed. As evidências são informadas pela pessoa, não verificadas de forma independente.

## ADR-0001
Reaproveitar Next.js e JSZip; evitar backend e dependências novas. Memória da sessão mais exportação explícita. Um futuro espaço de trabalho com servidor exige revisão própria de consentimento e segurança.

## Tarefas
TASK-DASH-001 especificação; TASK-DASH-002 parser e modelo; TASK-DASH-003 interface; TASK-DASH-004 testes; TASK-DASH-005 navegação e verificação da entrega.

## Qualidade e evidências
Rodar `node --test site/app/dashboard/model.test.mjs` e o build/verificação de tipos do portal. A CI e a publicação no navegador precisam ser confirmadas de forma independente. Aprovação humana da entrega pendente.

## Incremento do Painel 2.0
RF-DASH-009 vários espaços de trabalho (no máximo 20); RF-DASH-010 armazenamento local com adesão explícita e revogação; RF-DASH-011 seleção acessível de arquivo e arrastar e soltar; RF-DASH-012 arrastar e selecionar no Kanban; RF-DASH-013 prévia Mermaid em iframe isolado (sandbox) com renderização estrita; RF-DASH-014 barra lateral responsiva e controles de idioma. ADR: manter o estado na sessão por padrão, armazenamento no navegador opcional, sem backend. Aceitação: importar dois projetos, editar e alternar sem perda de dados, recarregar só depois da adesão, revogar e limpar o estado salvo, mover tarefa pelos dois controles, renderizar um bloco Mermaid válido, preservar o Builder. Verificação no navegador e na CI pendente.

## Painel 2.1 - FEAT-PORTAL-009

### Product Brief
Melhorar a validação prática com dois projetos, eliminando importações duplicadas ambíguas e adicionando ações de ciclo de vida, uma hierarquia de navegação responsiva, tradução completa da interface, nomes de exportação mais seguros e diagramas de arquitetura utilizáveis.

### Requisitos e aceitação
- RF-DASH-015: cada espaço de trabalho recebe um ID interno estável `proj-*`; migrar os arrays persistidos da versão 2.0 sem descartar projetos nem o estado de suas tarefas e evidências.
- RF-DASH-016: recusar novas importações com ID existente ou título igual (sem diferenciar maiúsculas); duplicados antigos continuam acessíveis para renomear ou excluir manualmente.
- RF-DASH-017: renomear projetos com validação de unicidade e tamanho; arquivar/restaurar sem excluir documentos; excluir só depois de confirmação.
- RF-DASH-018: exportar JSON com nome de arquivo do projeto saneado e metadados. Projetos arquivados também podem ser exportados.
- RF-DASH-019: remover a navegação de seções duplicada no desktop; usar a barra lateral do espaço de trabalho.
- RF-DASH-020: traduzir todos os controles do espaço de trabalho e as mensagens de status para inglês, português do Brasil e espanhol. O conteúdo importado nunca é traduzido automaticamente.
- RF-DASH-021: o visualizador Mermaid oferece zoom, ajuste, ampliar/fechar (Esc) e uma prévia isolada.
- RNF-DASH-010: respeitar a adesão à persistência local; preservar a chave de armazenamento existente e a revogação de privacidade.
- RNF-DASH-011: nunca transmitir os dados do projeto importado nem criar contas.
- RNF-DASH-012: preservar o Builder, o portal e o Academic Lab.

### Arquitetura / ADR
Manter a exportação estática do Next.js, o estado do React no navegador e o adaptador JSZip. A identidade do projeto pertence ao invólucro do espaço de trabalho no cliente; manter o JSON compatível com a 2.0, aceitando objetos antigos sem ID. A migração no navegador atribui IDs antigos reproduzíveis pela posição na lista. IDs novos são gerados no cliente. Espaços de trabalho arquivados ficam somente leitura até serem restaurados. O código Mermaid é validado antes de renderizar em modo estrito dentro de um iframe isolado.

### Verificação planejada
- A migração de dois projetos antigos mantém IDs distintos e as tarefas já registradas.
- Importar duplicados não sobrescreve espaços de trabalho existentes.
- Renomear, arquivar, restaurar, excluir e nomes de JSON específicos do projeto.
- Importação do ZIP do Builder, rastreabilidade, lacunas de qualidade e armazenamento opcional depois da atualização.
- Zoom, ajuste, layout ampliado e Esc; nenhum script executado a partir de diagramas importados.
- EN/PT/ES nos controles e status.
- Rodar os testes de modelo em Node, a verificação de tipos do TypeScript e a exportação do Next.js no GitHub Actions.
- Regressão manual no navegador, em desktop e celular.

### Status
Mudanças de código publicadas na main. Funções do modelo exercitadas com entradas representativas. Resultados da CI, publicação e confirmação da interação de ponta a ponta pendentes. Aprovação humana pendente.

### Atualização da verificação
Em 10/11/2026, onze asserções do modelo foram exercitadas no ambiente da ferramenta e passaram, cobrindo o parser do Builder, PRD ausente, snapshots malformados, lacunas de evidência, migração de dados antigos, IDs/nomes duplicados e o slug do nome de exportação. Build da CI/Next.js e regressão no navegador continuam pendentes. As mudanças estáticas estão na main; a situação da publicação no GitHub Pages não foi verificada de forma independente.

## Painel 2.2 - FEAT-PORTAL-010

### Product Brief
Melhorar a experiência validada do Painel 2.1 na exploração de diagramas e na gestão diária de projetos, sem modificar as exportações do Builder, o Academic Lab ou os espaços de trabalho persistidos.

### PRD / Critérios de aceitação
- RF-DASH-022: a prévia Mermaid fica centralizada na área disponível em qualquer largura de tela suportada.
- RF-DASH-023: o ajuste à tela calcula uma escala real a partir do viewBox do SVG e da largura e altura disponíveis. O zoom continua possível a partir da escala ajustada.
- RF-DASH-024: ampliar usa a tela disponível e Esc fecha; a rolagem acontece na área do diagrama, não dentro do iframe do SVG renderizado.
- RF-DASH-025: as ações de projeto mostram avisos traduzidos e fecháveis de sucesso, erro e informação; um aviso anterior de duplicado é limpo depois de uma ação bem-sucedida.
- RF-DASH-026: trocar de projeto limpa avisos antigos e mostra os dados atuais do projeto selecionado.
- RNF-DASH-013: o SVG continua em sandbox com scripts restritos e uma Content Security Policy restritiva; nunca executar o código Mermaid importado.
- RNF-DASH-014: nenhuma mudança de esquema ou de chave de armazenamento; os espaços de trabalho em JSON existentes continuam importáveis, com IDs de projeto e estados de arquivamento preservados.
- RNF-DASH-015: o foco do teclado é visível, os controles de zoom têm rótulo e o visualizador ampliado aceita Esc e trava a rolagem da página.

### HLD / LLD
Código Mermaid em Markdown -> renderizador Mermaid estrito -> SVG serializado -> iframe isolado com rolagem desativada. Um módulo puro de dimensionamento lê o viewBox do SVG e o encaixa na área observada do elemento pai. O contêiner externo de rolagem cuida dos dois eixos. O diagrama ampliado abre como diálogo de tamanho fixo; o ResizeObserver recalcula a escala ajustada. A interface guarda um zoom manual opcional, zerado pelo Ajustar. Os avisos usam estado explícito (tipo/mensagem), podem ser fechados e são atualizados nas ações de projeto.

### ADR-0022
Manter o iframe isolado com SVG em vez de injetar o SVG no DOM principal. Um único contêiner de rolagem evita barras de rolagem aninhadas, enquanto um iframe do tamanho do SVG e um palco centralizado preservam a geometria do diagrama. Não mudar a serialização dos projetos, para manter compatibilidade com os arquivos dos usuários.

### Tarefas e portões de qualidade
- TASK-DASH-022: adicionar funções puras de layout do diagrama e testes de unidade.
- TASK-DASH-023: substituir o dimensionamento do visualizador e o comportamento de ampliar.
- TASK-DASH-024: adicionar avisos traduzidos nas ações de projeto e limpeza de mensagens antigas.
- TASK-DASH-025: refinar o CSS responsivo e os estados de foco.
- TASK-DASH-026: ampliar os testes no GitHub Actions e verificar o build do site estático.
- TASK-DASH-027: testar o Library Manager, o Events Manager, a revogação de privacidade e o zoom do Mermaid em desktop e celular.

### Evidências
Verificações do modelo: 11/11 passaram em avaliação JavaScript. Verificações de dimensionamento do diagrama: 4/4 passaram em avaliação JavaScript. São asserções locais no ambiente da ferramenta, não a afirmação de testes no navegador ou CI concluídos. O workflow do GitHub Pages agora roda as duas suítes de teste antes do build. Build/verificação de tipos, sucesso da publicação e regressão visual e de teclado aguardam confirmação independente.
