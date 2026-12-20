# Passagem de trabalho entre agentes
Use a issue existente ou o `.spection/state.md`, não os dois. Atualize em um ponto de controle relevante ou antes de trocar de agente. Seja breve; não copie o histórico da conversa nem segredos.

## Formato do ponto de controle
- Tarefa ativa e referência da spec:
- Branch e commit HEAD:
- Mudanças sem commit (só os caminhos):
- Decisões e restrições:
- Verificações reais (comando, resultado, link da evidência):
- Bloqueios e critérios de aceitação restantes:
- Próxima menor ação:

## Retomada
1. Leia só o AGENTS.md e o ponto de controle.
2. Compare a branch, o HEAD e o git status com o ponto de controle. Preserve mudanças sem relação; reconcilie as diferenças antes de editar.
3. Leia a spec referenciada e só os arquivos/skills afetados. Reaproveite evidências válidas; não presuma que as verificações passaram.
4. Siga com a próxima ação, rode as verificações aplicáveis e atualize o mesmo ponto de controle.
5. Pare na aceitação; informe os bloqueios e a situação da implantação. Nunca faça commit de segredos nem implante sem aprovação.

Codex e Claude Code usam o mesmo ponto de controle. Um CLAUDE.md mínimo pode apontar o Claude para o AGENTS.md; evite copiar as regras. Nenhum serviço, agente ou API extra é necessário.
