# ADR-0001 - Python e SQLite

Status: base proposta, implementada localmente; revisão humana pendente.
Contexto: demonstrar requisitos e evidências sem serviços externos.
Opções: armazenamento só no navegador, Python com SQLite, stack web completa.
Decisão: biblioteca padrão do Python e SQLite, para testes locais determinísticos e uma superfície pequena de aprendizado.
Consequências: sem autenticação multiusuário, hospedagem de produção nem acesso web simultâneo. Reavaliar ao adicionar uma API web.
