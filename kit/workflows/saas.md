# Prontidão para SaaS (opcional)
Use a MSS e os níveis de risco existentes por mudança; este perfil não cria documentos nem dependências obrigatórios. Registre os controles aplicáveis na spec da funcionalidade existente e aponte as evidências reais de teste.

| Área | Evidência mínima de aceitação, quando aplicável |
| --- | --- |
| Isolamento entre clientes (tenants) | Dois tenants; testes negativos de acesso por API, exportação, jobs e armazenamento; identidade do tenant derivada no servidor |
| Autorização | Testes negativos por papel e por objeto; falha segura (fail-closed) |
| Direitos e créditos de IA | Aplicação no servidor; reserva/débito atômico, requisições simultâneas, novas tentativas, estorno e testes de esgotamento |
| Cobrança | Assinaturas do provedor verificadas, proteção contra repetição, processamento idempotente de webhooks, testes de conciliação e cancelamento; só ambiente de testes (sandbox) até a aprovação |
| Privacidade | Minimização de dados, retenção/exclusão, controles de acesso e tratamento de dados por IA aprovado; revisão qualificada de LGPD |
| Web/mobile | Contratos de API compartilhados e versionados, revogação de tokens, armazenamento seguro no dispositivo e testes de compatibilidade |
| Experiência do produto | Regras aplicáveis do [perfil de experiência do produto](../templates/pt-BR/docs/product-experience.md), com evidências |
| IA | Validação de saída estruturada, tratamento de documentos não confiáveis, revisão humana, limites de uso e telemetria de custo |
| Recuperação | Backup independente, recuperação testada, rollback/reconciliação de migrações e verificações essenciais de ponta a ponta |
| Cadeia de suprimentos | Auditorias reais dos lockfiles, SBOM e achados revisados dos componentes implantados |

Em Laravel/PHP, use o Composer audit e os testes do projeto; em Vue, o workflow npm existente; em Flutter, `flutter analyze` e `flutter test`, mais um verificador de vulnerabilidades revisado que suporte Dart. Não afirme que isso é gerado pela CLI atual. Fixe as versões das ferramentas e use CI com menor privilégio. Nada de credenciais reais nem dados de estudantes nos dados de teste.

A entrega segue as regras GO/PILOT/NO-GO do AGENTS.md. Uma falha em teste de isolamento, integridade da cobrança ou controle de créditos bloqueia o escopo afetado. Nenhuma implantação em produção sem aprovação explícita.
