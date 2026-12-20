---
name: quality-gate
description: Examina a funcionalidade contra os critérios de aceitação e os atributos de qualidade. Executa as verificações automáticas disponíveis e registra comandos, resultados, limitações e evidências. Nunca afirma que passou um teste que não foi executado.
---

# Skill SPECTION: quality-gate

## Objetivo
Examinar a funcionalidade contra os critérios de aceitação e os atributos de qualidade. Executar as verificações automáticas disponíveis e registrar comandos, resultados, limitações e evidências. Nunca afirmar que passou um teste que não foi executado.

## Entradas
- Contexto aprovado atual do projeto e IDs dos requisitos relacionados
- Especificações existentes, ADRs relevantes e convenções do projeto
- Retorno e restrições das pessoas responsáveis

## Fluxo
1. Leia o `AGENTS.md` e a documentação aplicável.
2. Identifique fatos faltantes, riscos e dependências não resolvidas.
3. Reaproveite evidências válidas; atualize a spec/issue existente ou `docs/traceability.md` só quando necessário, preservando os IDs estáveis dos requisitos. Classifique como BLOQUEIO, ADIADO ou NÃO SE APLICA conforme o AGENTS.md.
4. Ligue os entregáveis aos critérios de aceitação e aos métodos de verificação. Em um escopo de entrega reduzido, verifique a configuração real de produção, o isolamento seguro por padrão (inclusive servidor/API e jobs, quando aplicável), testes de acesso negado, dependências compartilhadas e a preservação dos dados e direitos existentes. Esconder a interface ou passar em testes de simulador não é prova.
5. Informe as premissas, as decisões pendentes e o próximo ponto de aprovação humana.

## Segurança e qualidade
Não invente requisitos de negócio, aprovações, resultados de testes, citações de fontes nem status de implantação. Nunca revele segredos. Separe evidências verificadas de propostas.

## Entregável
Evidências concisas e decisão delimitada em um registro existente; crie um documento separado só quando houver justificativa.
