# Entrega: Evidências → Aprovação → Implantação → Observação

1. Confirme os requisitos revisados e os resultados de aceitação.
2. Registre os comandos e resultados dos testes, os riscos em aberto e as limitações conhecidas.
3. Classifique bloqueios e trabalho adiado conforme o AGENTS.md. Se as funcionalidades inacabadas forem independentes, proponha um escopo de entrega menor e obtenha aprovação explícita; mantenha no registro de entrega existente os critérios pendentes, o responsável e o gatilho de reativação.
4. Isole as funcionalidades adiadas com flags desligadas em produção e seguras por padrão (fail-closed), ou separação equivalente (servidor/API, rotas, jobs e permissões, quando aplicável). Verifique os serviços reais, testes de acesso negado, dependências compartilhadas e a preservação dos dados e direitos existentes. Nada de simuladores nem registros fictícios em produção; mantenha NO-GO se o isolamento não for seguro ou se restar um bloqueio no escopo mantido.
5. Revise controle de acesso, segredos, risco das dependências e obrigações de privacidade; preserve as verificações aplicáveis de migração, backup, rollback e recuperação.
6. Obtenha autorização explícita antes da implantação ou de mudanças destrutivas; libere só o escopo aprovado e verificado. Observe métricas e incidentes reais; registre a situação real da implantação e as funcionalidades adiadas.
7. Religue funcionalidades adiadas só quando seus critérios pendentes, a verificação e a aprovação exigida passarem. Não crie artefatos redundantes.

O SPECTION Kit não implanta nada automaticamente.
