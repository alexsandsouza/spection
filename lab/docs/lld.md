# LLD

Registry(db=':memory:'): cria a tabela students(code TEXT PRIMARY KEY, name TEXT NOT NULL).
add(code,name): remove espaços, coloca o código em maiúsculas, valida o padrão e o tamanho do nome; INSERT parametrizado em transação; duplicado gera ValueError.
list(): SELECT ordenado por código, devolve lista de tuplas.
close(): libera a conexão com o banco.
Erros: entrada inválida ou duplicada gera ValueError. Nenhuma aprovação ou resultado de teste inventado.
