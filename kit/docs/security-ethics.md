# Segurança, privacidade e IA responsável

O SPECTION é um apoio ao processo, **não uma certificação nem garantia de conformidade**. As organizações devem obter revisão jurídica e de segurança especializada para o seu contexto.

## Ameaças a considerar

- Injeção de prompt por entradas do usuário, documentos, resultados de busca e saídas de ferramentas
- Tentativas de jailbreak e comportamento inseguro do modelo
- Vazamento de informações sensíveis por prompts, logs, embeddings, telemetria e respostas
- Autoridade excessiva dos agentes, uso não pretendido de ferramentas e escalonamento de privilégios
- Uso inseguro das respostas (SQL, comandos de shell, HTML, código, URLs externas)
- Riscos na cadeia de suprimentos de modelos e dependências
- Conteúdo de recuperação envenenado, índices vetoriais manipulados e citações enganosas
- Abuso de custo (denial-of-wallet), cotas, picos de latência e falhas de serviço

## Controles

1. Menor privilégio para usuários, modelos, agentes e integrações.
2. Validação rígida de esquema e codificação da saída nas fronteiras de confiança.
3. Credenciais em gerenciadores de segredos / variáveis de ambiente; nunca faça commit de segredos.
4. Autorização humana para pagamentos, exclusão de dados, alterações em massa, mensagens e implantação.
5. Revisão de fornecedores e de transferência de dados; minimize os dados enviados aos fornecedores de modelos.
6. Limites de requisição, orçamentos, novas tentativas, disjuntores (circuit breakers) e planos de resposta a incidentes.
7. Conjuntos de avaliação significativos, cobrindo uso indevido, entradas em vários idiomas, afirmações falsas e regressões.
8. Registre evidências reais, versões dos modelos e incertezas; não invente métricas.

## Revisão ética do projeto

Pergunte: o sistema é acessível? As pessoas sabem onde a IA é usada? Os impactos sobre grupos vulneráveis foram avaliados? A automação é reversível? Os danos podem ser observados e contestados? A privacidade é respeitada?

## Referências

- [OWASP Top 10 para aplicações com LLM](https://genai.owasp.org/llm-top-10/)
- [OWASP Agentic AI](https://genai.owasp.org/)
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)
- [Texto oficial da LGPD](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm)

As normas evoluem. Consulte as fontes oficiais e a jurisdição aplicável antes de declarar conformidade.
