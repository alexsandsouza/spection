---
name: adr
description: Registra uma decisão de arquitetura por vez: contexto, decisão proposta, alternativas consideradas, consequências e status explícito de revisão. Não aceita decisões em silêncio.
---

# Skill SPECTION: adr

## Objetivo
Registra uma decisão de arquitetura por vez: contexto, decisão proposta, alternativas consideradas, consequências e status explícito de revisão. Não aceita decisões em silêncio.

## Entradas
- Contexto aprovado atual do projeto e IDs dos requisitos relacionados
- Especificações existentes, ADRs relevantes e convenções do projeto
- Retorno e restrições das pessoas responsáveis

## Fluxo
1. Leia o `AGENTS.md` e a documentação aplicável.
2. Identifique fatos faltantes, riscos e dependências não resolvidas.
3. Redija ou revise `docs/adr/0001-template.md`, preservando os IDs estáveis dos requisitos.
4. Ligue os entregáveis aos critérios de aceitação e aos métodos de verificação.
5. Informe as premissas, as decisões pendentes e o próximo ponto de aprovação humana.

## Segurança e qualidade
Não invente requisitos de negócio, aprovações, resultados de testes, citações de fontes nem status de implantação. Nunca revele segredos. Separe evidências verificadas de propostas.

## Entregável
Documentos atualizados e revisáveis, com perguntas em aberto e rastreabilidade.
