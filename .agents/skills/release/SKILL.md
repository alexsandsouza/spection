---
name: release
description: Prepara notas de versão, planos de migração e rollback, evidências de teste, monitoramento e as aprovações responsáveis. Nunca implanta, muda permissões nem gera custos sem permissão explícita.
---

# Skill SPECTION: release

## Objetivo
Preparar notas de versão, planos de migração e rollback, evidências de teste, monitoramento e as aprovações responsáveis. Nunca implantar, mudar permissões nem gerar custos sem permissão explícita.

## Entradas
- Contexto aprovado atual do projeto e IDs dos requisitos relacionados
- Especificações existentes, ADRs relevantes e convenções do projeto
- Retorno e restrições das pessoas responsáveis

## Fluxo
1. Leia o `AGENTS.md` e a documentação aplicável.
2. Identifique fatos faltantes, riscos e dependências não resolvidas.
3. Reaproveite as evidências existentes e registre as verificações aplicáveis de backup, recuperação, rollback e aprovação. Classifique bloqueios e trabalho adiado conforme o AGENTS.md; não exija simulações formais de desastre em toda entrega.
4. Se o trabalho pendente for independente, proponha um escopo de entrega menor para aprovação explícita; verifique o isolamento seguro por padrão das funcionalidades, os serviços reais, os direitos existentes e a segurança das dependências conforme o AGENTS.md. Nunca implante dados simulados nem contorne bloqueios do escopo mantido.
5. Ligue os entregáveis aos critérios de aceitação e aos métodos de verificação; registre no registro de entrega existente os itens adiados, os responsáveis e as condições de reativação.
6. Informe as premissas, as decisões pendentes e o próximo ponto de aprovação humana. Religue funcionalidades adiadas só depois que seus critérios, evidências e aprovação exigida passarem.

## Segurança e qualidade
Não invente requisitos de negócio, aprovações, resultados de testes, citações de fontes nem status de implantação. Nunca revele segredos. Separe evidências verificadas de propostas.

## Entregável
Decisão GO/PILOT/NO-GO delimitada, com evidências e aprovações no registro de entrega existente; sem artefatos redundantes.
