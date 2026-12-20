---
name: product-experience
description: Aplica o perfil de experiência do produto do SPECTION ao especificar, construir ou revisar sites, sistemas web, apps ou interfaces SaaS, os fluxos usados pelas pessoas e os contratos por trás deles.
---

# Skill SPECTION: product-experience

## Objetivo
Tornar toda mudança visível ao usuário consistente, acessível, correta com os dados e segura de integrar, usando o perfil de experiência do produto.

## Entradas
- `docs/product-experience.md` no projeto, ou `kit/templates/pt-BR/docs/product-experience.md` no SPECTION
- A spec da funcionalidade ativa, o protótipo aprovado e o arquivo de contratos
- Os tokens de design e os componentes compartilhados existentes
- O guia de padrão visual aprovado (escala de fontes, cores, espaços, regras de composição)

## Fluxo
1. Leia o `AGENTS.md`, a spec ativa e só as seções do perfil que se aplicam à mudança.
2. Liste na spec as regras aplicáveis, com a evidência de aceitação de cada uma; marque as demais como NÃO SE APLICA, com o motivo.
3. Reaproveite os tokens, o shell compartilhado e os componentes compartilhados; proponha novos tokens ou componentes em vez de fixar valores no código. Confira contra o guia de padrão visual os tamanhos de fonte, a exibição de dinheiro (centavos em linha; em expoente só a partir de 28 px), as cores de zero e de sinal, a estrutura da página e os menus de seção.
4. Confira o arquivo de contratos: use só endpoints prontos; entregue o resto desligado por configuração, com dados fictícios identificados.
5. Verifique com checagens reais (acessibilidade, larguras de tela, os dois temas, testes) e informe evidências, limitações e pendências.

## Segurança e qualidade
Não invente resultados de testes, notas de acessibilidade, números de desempenho nem aprovações. Nunca apresente dados fictícios ou ações indisponíveis como reais. Encaminhe questões de privacidade e jurídicas a revisores qualificados.

## Entregável
Uma mudança cujas regras aplicáveis do perfil estão registradas na spec e comprovadas por evidências reais.
