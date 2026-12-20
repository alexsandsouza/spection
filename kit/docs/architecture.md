# Arquitetura de referência do SPECTION

Este diagrama é uma **arquitetura de referência** proposta, não uma exigência para toda aplicação. Gateway de IA, agentes e busca vetorial são opcionais.

```mermaid
flowchart TB
  A["SDD do SPECTION: Brief · PRD · HLD · LLD · ADR"] --> B["Aplicação / API: UX · Autenticação · Regras de negócio"]
  B --> C["Gateway de IA opcional: Roteamento de modelos · Políticas · Limites · Custo"]
  C --> D["Modelos / Fornecedores"]
  C --> E["Agentes · Ferramentas · MCP"]
  C --> F["Recuperação / RAG · Bancos vetoriais"]
  E --> G["Serviços / bancos de dados aprovados"]
  F --> G
  H["Governança: Privacidade · Modelagem de ameaças · Avaliações · Proteções · Monitoramento · Aprovação humana"] -. aplica-se a .-> A
  H -. aplica-se a .-> B
  H -. aplica-se a .-> C
  H -. aplica-se a .-> E
```

## Camadas

| Camada | Responsabilidade | Opcional? |
|---|---|---|
| SDD e revisão | rastreabilidade, specs, decisões de arquitetura, aprovação | Não |
| Aplicação | experiência do usuário, regras de negócio, autenticação, controle de acesso | Depende do sistema |
| Gateway de IA | roteamento de modelos, cotas, higiene dos logs, limites de requisição | Sim |
| Modelos e agentes | geração, planejamento, recuperação, ferramentas supervisionadas | Sim |
| Dados | bancos SQL/NoSQL/vetoriais escolhidos pelos padrões reais de acesso | Sim |
| Governança | privacidade, segurança, avaliação e responsabilização | Não |

## Processo de decisão de arquitetura

Documente primeiro os requisitos de negócio e de qualidade; depois compare as alternativas em um ADR. Avalie latência, disponibilidade, segurança, dependência de fornecedor, acessibilidade, custo e complexidade operacional. Não escolha bancos vetoriais, provedores de nuvem ou agentes só porque estão na moda.

## Cuidados com sistemas de IA

Aplique o menor privilégio às ferramentas, trate os dados recuperados e gerados pelo modelo como não confiáveis, restrinja o acesso à rede e ao sistema de arquivos, separe as instruções do usuário dos documentos recuperados, registre logs com segurança e exija aprovação explícita para efeitos externos.

## Relação com o HLD e o LLD

O HLD responde quais serviços existem e como se comunicam; o LLD define os contratos dos endpoints, o esquema de dados, os casos de erro e as regras de implementação; o ADR registra por que as escolhas de projeto foram feitas.
