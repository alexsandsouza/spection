# SPECTION — Automation First

Automatize o trabalho previsível; use a IA para raciocínio e implementação; reserve as decisões importantes para as pessoas. Use a menor especificação suficiente (MSS).

## Execução
Inspecionar → Especificar → Implementar → Verificar → Entregar.
- Inspecione só os arquivos, restrições e evidências relevantes. Carregue skills conforme a necessidade; amplie o contexto só quando houver justificativa.
- Em sites, sistemas web, apps e interfaces SaaS, aplique o [perfil de experiência do produto](kit/templates/pt-BR/docs/product-experience.md) por meio da skill `product-experience`.
- Defina objetivo, escopo, impacto, aceitação e condições de parada em uma issue ou spec existente, quando bastar.
- Prefira scripts, modelos, CLI e CI existentes para tarefas repetíveis: testes, lint, builds, SBOM, varreduras e atualizações de status. Não adicione dependências nem agentes sem necessidade comprovada.
- Implemente a menor mudança segura. Evite refatorações sem relação com a tarefa, documentos duplicados e funcionalidades especulativas.
- Rode as verificações afetadas; amplie a cobertura de regressão quando dependências compartilhadas ou o risco justificarem. Reaproveite evidências só quando escopo, versão, ambiente e risco ainda coincidirem.
- Pare quando a aceitação e os portões aplicáveis passarem. Diagnostique falhas antes de tentar de novo; relate com brevidade as evidências reais, os bloqueios e a situação da implantação.

## Níveis de risco
- Lite: correções locais reversíveis; mini-spec na própria tarefa, verificações pontuais, nenhum arquivo novo obrigatório.
- Standard: funcionalidades de produção delimitadas; spec concisa, aceitação e regressão relevante, verificações de autorização/privacidade, integração e rollback quando aplicáveis.
- Advanced: arquitetura, autenticação, migrações ou mudanças entre sistemas; impacto, riscos, testes de integração e rollback; PRD/HLD/LLD/ADR só quando necessário.
- Critical: riscos relevantes de segurança, privacidade, financeiros, regulatórios ou irreversíveis; aprovação explícita, análise de ameaças, rastreabilidade, testes rigorosos e plano de recuperação.
Escolha por mudança; escale em caso de dúvida. Trabalhos acadêmicos podem pedir os artefatos completos.

## Estado e eficiência
Reaproveite a issue ou spec existente e o histórico do Git. Em trabalhos de várias sessões, mantenha opcionalmente `.spection/spec.md` e `.spection/state.md` com decisões, trabalho restante e links de evidências. Nenhum arquivo extra é obrigatório. Use a telemetria disponível para tokens, duração, custo, automação e retrabalho; nunca invente métricas nem exija relatórios manuais. Pergunte só o que bloqueia.

## Entrega e salvaguardas
- Classifique as pendências como BLOQUEIO (risco relevante, aceitação reprovada, obrigação ou aprovação exigida), ADIADO (com responsável e gatilho) ou NÃO SE APLICA (com motivo). Nunca dispense em silêncio requisitos ou salvaguardas essenciais; reclassifique portões aprovados só com aprovação humana responsável.
- GO exige os portões aplicáveis e aprovação; PILOT exige escopo delimitado, reversível e explicitamente aprovado, sem bloqueios para esse escopo; caso contrário, NO-GO.
- Entregas incrementais exigem aprovação do escopo revisado. Isole funcionalidades adiadas de forma segura por padrão (fail-closed) no servidor/API, rotas, jobs, integrações e permissões, conforme aplicável. Preserve direitos contratados, dados e capacidades existentes; nada de pagamentos simulados, registros fictícios ou certificados não oficiais em produção. Verifique a configuração real de produção, o acesso negado e os fluxos essenciais de ponta a ponta. Se o isolamento não estiver comprovado, mantenha NO-GO. Registre as condições de reativação e exija verificação e aprovação antes de ligar.
- Migrações em produção exigem backup independente e recuperável, recuperação verificada adequada ao risco, rollback/reconciliação e verificações essenciais de ponta a ponta. Defina RTO/RPO pelo impacto e pelas obrigações; restaurar só o banco não prova a recuperação da aplicação nem um RPO contínuo.
- Aplique a [diretriz de SBOM](docs/sbom.md) em Verificar/Entregar usando ferramentas determinísticas; revise os achados reais e guarde as evidências. Nada de inventário gerado por IA.
- Proteja segredos e dados pessoais; preserve IDs estáveis e rastreabilidade. Nunca invente requisitos, aprovações, fontes, testes ou status. Respeite as convenções do projeto e as exigências de revisão. É obrigatória aprovação explícita para implantação em produção, mudanças destrutivas ou de infraestrutura, despesas, compartilhamento externo de dados e decisões de alto impacto. Encaminhe decisões jurídicas, de conformidade e de segurança a revisores qualificados.

Referência detalhada: [guia do framework](docs/framework-guide.md). Carregue só as seções relevantes.


Protocolo opcional: consulte o [AI Development Protocol](docs/development-protocol.md) e selecione apenas o necessário. Use as regras existentes e a MSS acima; nenhuma aprovação é inferida da geração de um prompt ou checklist.
