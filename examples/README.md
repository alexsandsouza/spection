# Exemplos do SPECTION

São exercícios ilustrativos de especificação, não aplicações implantadas.

## 1. API de agendamentos (software convencional)
Leia o [exemplo prático](../docs/developer-guide.md). Comece pelo RF-001, criação do agendamento, e pelo RF-002, prevenção de conflitos. Projete o limite da transação e teste requisições simultâneas. Registre os resultados na matriz de rastreabilidade.

## 2. Assistente de documentos com IA
Especifique as fontes aprovadas, as permissões e as citações. Compare busca determinística com RAG em um ADR. Defina a recusa quando não houver evidência, teste injeção de prompt e recuperação não autorizada, e meça qualidade, latência p95 e custo. Use o [workflow de integração com IA](../kit/workflows/ai-integration.md) e o [modelo de avaliação](../kit/docs/model-evaluation.md).

## 3. Aplicação existente
Escolha uma mudança pequena, levante o comportamento atual, escreva um teste de aceitação e a spec da funcionalidade, e então implemente uma alteração mínima. Siga o [workflow de correção de bugs](../kit/workflows/bug-fix.md).

Nenhum exemplo afirma testes executados ou prontidão para produção.
