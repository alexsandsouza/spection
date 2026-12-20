# Engenharia de software responsável

## Alinhamento com o mercado

Valide o problema com interessados reais. Defina resultados mensuráveis e restrições antes de escolher a tecnologia. Priorize funcionalidades valiosas e viáveis, acessibilidade, manutenibilidade e custo total. Avalie os resultados depois da entrega, em vez de confundir funcionalidade entregue com impacto.

## Portões de segurança, privacidade e ética

Antes de implementar: identifique os ativos, as fronteiras de confiança, os casos de uso indevido, a classificação dos dados, as obrigações aplicáveis e os responsáveis. Use menor privilégio, gestão de segredos, validação de entradas, revisão de dependências e padrões seguros. Em funcionalidades com IA, trate injeção de prompt, autonomia excessiva, vazamento de dados, tratamento inseguro das respostas, envenenamento da recuperação (RAG) e abuso de custo.

Antes de entregar: execute os testes aplicáveis e registre as evidências reais; revise avisos de privacidade, retenção, consentimento ou outra base legal quando aplicável (como a LGPD), acessibilidade e danos previsíveis. Ofereça revisão humana e meios de contestação para decisões automatizadas relevantes. Exija aprovação humana para mudanças em produção e ações sensíveis.

Depois de entregar: monitore confiabilidade, custo, incidentes de segurança e resultados para os usuários; documente o rollback e o tratamento de incidentes.

## Projeto específico para IA

Compare abordagens determinísticas com alternativas baseadas em modelos. Avalie qualidade, latência, custos, privacidade e comportamento em falhas com casos representativos. Use gateways de IA, RAG, agentes, bancos vetoriais ou serviços de nuvem só quando houver justificativa. Veja a [avaliação de modelos](../kit/docs/model-evaluation.md), a [arquitetura de IA](../kit/docs/architecture.md) e as [orientações de segurança](../kit/docs/security-ethics.md).

O SPECTION não é certificação nem parecer jurídico. Busque revisão qualificada para as leis relevantes, setores regulados e requisitos de segurança. Uma lista de verificação não garante segurança nem resultados éticos.
