# HLD

```mermaid
flowchart LR
  Demo[Demonstração local] --> Registry[Serviço de cadastro]
  Registry --> SQLite[(SQLite)]
  Tests[Testes de unidade] --> Registry
```

Processo Python local, serviço de cadastro e limite de persistência no SQLite. Sem rede, API web ou integração com instituição. O banco padrão fica em memória; o caminho de um banco em arquivo é opcional e explícito. Uma futura interface web exige modelo de ameaças e projeto de autorização próprios.
