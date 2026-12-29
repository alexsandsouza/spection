# Guia do framework SPECTION

## Finalidade e público

O SPECTION ajuda desenvolvedores, arquitetos, estudantes e equipes a construir software que resolve problemas reais e validados dos usuários. Ele combina desenvolvimento orientado por especificações, harness de agentes e engenharia baseada em evidências. Atende tanto aplicações convencionais quanto produtos que integram IA; um LLM não é dependência obrigatória da aplicação.

## Automation First

Use a automação determinística que já existe para testes, builds, inventários e atualizações rotineiras de status. Carregue skills e arquivos conforme a necessidade, reaproveite uma única issue/spec e as evidências válidas, e guarde só as decisões e o trabalho restante quando preciso. Meça tokens, duração, custo e retrabalho quando houver telemetria; não exija relatórios extras. O ciclo de vida detalhado abaixo é uma referência, não uma lista obrigatória de artefatos. Veja as [regras dos agentes](../AGENTS.md).

## AI Development Protocol

Use o [catálogo de 30 protocolos](development-protocol.md) no Portal ou CLI para orientar tarefas de todo o ciclo de vida. Os protocolos são opcionais e respeitam a execução adaptativa: a mesma regra de MSS, evidências reais e aprovação humana permanece. Use o registro de Quality Gates como apoio de revisão, nunca como autorização automática.

## Como o framework funciona

| Etapa | Entrada | Entregável | Portão |
|---|---|---|---|
| Descobrir | Ideia de negócio, entrevistas | Product Brief, métricas de sucesso | Interessados validam o problema e o escopo |
| Especificar | Brief revisado | PRD, IDs de RF/RNF, critérios de aceitação | Requisitos revisados e testáveis |
| Projetar | Requisitos | HLD, ADRs, LLD | Alternativas e riscos revisados |
| Planejar | Funcionalidade aprovada | Spec da funcionalidade, plano, tarefas | Dependências e verificação definidas |
| Construir | Tarefas delimitadas | Código e testes | Mudanças revisáveis; verificações reais |
| Verificar | Implementação | Rastreabilidade e evidências de teste | Aceitação, segurança e revisão humana |
| Entregar | Incremento revisado | Notas de versão, rollback, monitoramento | Aprovação explícita para produção |
| Evoluir | Retorno e incidentes | Specs atualizadas e tarefas priorizadas | Impacto da mudança revisado |

O fluxo é iterativo, não uma cascata obrigatória. Revise as especificações quando as evidências mudarem. Mudanças pequenas podem usar documentos leves; mudanças arriscadas exigem análise mais profunda.

## Execução e entrega proporcionais
- Escolha o menor nível adequado por mudança, não apenas por setor ou projeto. Lite cobre protótipos de baixo risco e correções reversíveis; Standard cobre funcionalidades comuns de produção (inclusive na educação), com verificações funcionais, de autorização/privacidade, integração e rollback quando aplicáveis. Advanced continua sendo o escalonamento para arquitetura, autenticação e migrações; Critical vale para riscos relevantes de segurança, privacidade, financeiros, regulatórios ou irreversíveis. Um projeto Standard pode ter mudanças Advanced ou Critical.
- Classifique cada pendência como BLOQUEIO (risco relevante, critério de aceitação reprovado, obrigação vinculante ou aprovação exigida), ADIADO (melhoria não bloqueante com responsável e gatilho) ou NÃO SE APLICA (com motivo). Nunca dispense em silêncio requisitos aprovados, obrigações legais ou salvaguardas essenciais. Reclassifique um portão aprovado só com aprovação humana responsável e explícita.
- Reaproveite evidências que ainda correspondam ao escopo, versão, ambiente e risco afetados; rode de novo só quando mudanças, desatualização, falha ou um requisito vinculante as invalidarem. Aponte para a evidência existente em vez de copiá-la.
- Antes de implementar, combine os critérios de conclusão. Use um único registro de spec/issue/evidência quando bastar. Evite auditorias redundantes, artefatos especulativos, trabalho sem relação e operações que já falharam; diagnostique uma vez e tente de novo só com nova evidência ou alternativa justificada. Use contexto e verificações direcionados para economizar tokens e processamento.
- Em migrações de dados em produção, exija backup independente e recuperável, recuperação verificada adequada ao risco, rollback/reconciliação e verificações essenciais de ponta a ponta. Defina RTO/RPO pelo impacto real e pelos compromissos vinculantes; simulações formais de desastre completo e monitoramento contínuo de RPO não são portões universais. Restaurar só o banco de dados não prova a recuperação da aplicação nem um RPO contínuo.
- Decisão de entrega: GO só quando os critérios bloqueantes aplicáveis passarem e houver a aprovação humana exigida; PILOT só para escopo explicitamente autorizado, delimitado e reversível, com as salvaguardas essenciais e sem bloqueios pendentes para esse escopo; caso contrário, NO-GO. Informe com brevidade as evidências, os bloqueios restantes, os itens adiados e o próximo passo. Não implante nem gere custos sem autorização.

### Entrega incremental e isolamento de funcionalidades

- Prefira entregar aos poucos valor verificado e utilizável de forma independente. Quando uma funcionalidade não estiver pronta ou aprovada, avalie as dependências e proponha um escopo de entrega menor em vez de bloquear a entrega inteira. Obtenha aprovação humana responsável e explícita para o escopo revisado; mantenha os critérios pendentes da funcionalidade excluída e registre-a como ADIADA só para esta entrega (com responsável e gatilho de reativação). Nunca rebaixe um bloqueio que afete o escopo mantido.
- Isole funcionalidades adiadas com feature flags desligadas em produção e seguras por padrão (fail-closed), ou separação equivalente; aplique no servidor/API, rotas, jobs, integrações e permissões quando aplicável, não só na interface. Preserve direitos contratados, dados e capacidades já entregues; não introduza pagamentos simulados, registros fictícios ou certificados não oficiais em produção. Se o isolamento seguro não estiver comprovado, mantenha NO-GO para o escopo afetado.
- Verifique a configuração real de produção com as funcionalidades desligadas, a compatibilidade das dependências, testes de acesso negado e os fluxos essenciais de ponta a ponta; reaproveite evidências válidas e rode só as verificações complementares afetadas. Preserve as salvaguardas aplicáveis de backup, migração, rollback, monitoramento e aprovação. Registre no registro de entrega existente o escopo liberado, as funcionalidades desligadas, as evidências e as condições de reativação. Religue só depois que os critérios adiados, a verificação e a aprovação exigida passarem; pare quando os critérios de entrega forem atendidos.

Exemplo: liberar um portal de aprendizagem verificado, segurando o checkout e a emissão de certificado oficial ainda não aprovados. Desligue os caminhos reais de execução deles, preserve as assinaturas e certificados existentes e verifique o acesso acadêmico contra os serviços reais. Um bloqueio em um caminho compartilhado de autenticação ou migração de dados continua impedindo a entrega afetada. Nenhum artefato novo é obrigatório.

## Harness engineering

O harness é o sistema de contexto e controle em volta do modelo de IA: AGENTS.md, specs aprovadas, skills, ferramentas, limites de permissão e o retorno dos testes. A orientação prévia informa o agente antes da implementação; as verificações posteriores detectam problemas depois. Nenhuma das duas prova correção automaticamente. As permissões das ferramentas precisam ser impostas fora do modelo, não apenas pedidas nos prompts.

## Papéis

O dono do produto valida o valor e o escopo; quem desenvolve responde pela implementação e pelas evidências; arquitetos revisam as escolhas de projeto; especialistas em segurança e privacidade avaliam os riscos relevantes; uma pessoa responsável autoriza a produção. A IA apoia esses papéis e nunca substitui a responsabilidade.

## Experiência do produto

Em sites, sistemas web, apps e SaaS, aplique o [perfil de experiência do produto](../kit/templates/pt-BR/docs/product-experience.md): design system e guia de padrão visual primeiro, linguagem simples, dinheiro e datas corretos, correções auditáveis, contrato entre front-end e back-end, sessão segura e verificação real.

## Como começar

Use o [SPECTION Kit](../kit/README.md), o [fluxo do desenvolvedor](developer-guide.md) e a [arquitetura de referência](../kit/docs/architecture.md). Veja o [desenvolvimento responsável](responsible-development.md) para as salvaguardas.

## SBOM e cadeia de suprimentos de software

Aplique a [diretriz de SBOM](sbom.md) em Verificar e Entregar. Gere inventários legíveis por máquina para cada entrega, revise os achados de vulnerabilidades e licenças e guarde as evidências proporcionais ao risco.

