---
name: product-brief
description: Produz um Product Brief a partir de uma ideia trazida pelo usuário. Identifica atores, evidências do problema, objetivos, restrições, riscos, métricas de sucesso mensuráveis e o que fica fora do escopo. Nunca presume aprovação dos interessados.
---

# Skill SPECTION: product-brief

## Objetivo
Produz um Product Brief a partir de uma ideia trazida pelo usuário. Identifica atores, evidências do problema, objetivos, restrições, riscos, métricas de sucesso mensuráveis e o que fica fora do escopo. Nunca presume aprovação dos interessados.

## Entradas
- Contexto aprovado atual do projeto e IDs dos requisitos relacionados
- Especificações existentes, ADRs relevantes e convenções do projeto
- Retorno e restrições das pessoas responsáveis

## Fluxo
1. Leia o `AGENTS.md` e a documentação aplicável.
2. Identifique fatos faltantes, riscos e dependências não resolvidas.
3. Redija ou revise `docs/product-brief.md`, preservando os IDs estáveis dos requisitos.
4. Ligue os entregáveis aos critérios de aceitação e aos métodos de verificação.
5. Informe as premissas, as decisões pendentes e o próximo ponto de aprovação humana.

## Segurança e qualidade
Não invente requisitos de negócio, aprovações, resultados de testes, citações de fontes nem status de implantação. Nunca revele segredos. Separe evidências verificadas de propostas.

## Entregável
Documentos atualizados e revisáveis, com perguntas em aberto e rastreabilidade.
