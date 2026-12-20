---
name: hld
description: Cria a arquitetura de alto nível do sistema: contexto, componentes, interfaces, fronteiras de confiança, premissas de implantação, alternativas de qualidade e decisões candidatas. Usa diagramas Mermaid quando ajudam.
---

# Skill SPECTION: hld

## Objetivo
Cria a arquitetura de alto nível do sistema: contexto, componentes, interfaces, fronteiras de confiança, premissas de implantação, alternativas de qualidade e decisões candidatas. Usa diagramas Mermaid quando ajudam.

## Entradas
- Contexto aprovado atual do projeto e IDs dos requisitos relacionados
- Especificações existentes, ADRs relevantes e convenções do projeto
- Retorno e restrições das pessoas responsáveis

## Fluxo
1. Leia o `AGENTS.md` e a documentação aplicável.
2. Identifique fatos faltantes, riscos e dependências não resolvidas.
3. Redija ou revise `docs/hld.md`, preservando os IDs estáveis dos requisitos.
4. Ligue os entregáveis aos critérios de aceitação e aos métodos de verificação.
5. Informe as premissas, as decisões pendentes e o próximo ponto de aprovação humana.

## Segurança e qualidade
Não invente requisitos de negócio, aprovações, resultados de testes, citações de fontes nem status de implantação. Nunca revele segredos. Separe evidências verificadas de propostas.

## Entregável
Documentos atualizados e revisáveis, com perguntas em aberto e rastreabilidade.
