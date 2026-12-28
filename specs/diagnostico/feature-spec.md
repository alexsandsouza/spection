# Funcionalidade: diagnóstico de projetos existentes

**Status:** Implementada, aguarda revisão humana

## História de usuário
Como responsável por um projeto, quero um diagnóstico repetível e com evidências, para saber o que corrigir primeiro e acompanhar a evolução.

## Critérios de aceitação
- AC-001: Dado um projeto, quando rodo `diagnose`, então recebo um relatório em Markdown e outro em JSON, e nenhum arquivo do projeto muda.
- AC-002: Dado um segredo ou nome da lista, quando ele aparece no código ou no histórico, então o relatório diz onde está sem mostrar o valor.
- AC-003: Dado um diagnóstico anterior, quando o informo, então vejo o que é novo, o que continua e o que não aparece mais.
- AC-004: Dado algo que o comando não consegue verificar, então isso aparece no relatório.
- AC-005: Dada uma pasta de saída já usada, então nada é sobrescrito.

## Fora do escopo
Executar o código do projeto, usar a internet, corrigir achados e dar nota geral.

## Verificação
`python -m unittest discover -s kit/tests -v`

## Aprovação humana
[Responsável, data]
