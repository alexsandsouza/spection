# PRD

RF-001: cadastrar um estudante sintético com código normalizado DEMO-0001 e nome fictício.
RF-002: recusar códigos fora de DEMO-[0-9]{4} e nomes fora de 2 a 80 caracteres.
RF-003: recusar códigos duplicados sem sobrescrever.
RF-004: listar os registros ordenados por código.
RNF-001: usar SQL parametrizado; nenhuma chamada de rede.
RNF-002: banco em memória por padrão; nenhum dado real de estudante.
Aceitação: os cinco testes automatizados passam; revisão antes da entrega.
