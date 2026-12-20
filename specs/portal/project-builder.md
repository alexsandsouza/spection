# FEAT-PORTAL-007 - Criador de projetos interativo

Status: rascunho implementado; verificação pendente.

## Escopo
Assistente offline no navegador para descoberta do projeto, requisitos, arquitetura, planejamento de funcionalidades e exportação em ZIP. Sem inferência de IA, contas, persistência do conteúdo do projeto nem backend.

## Aceitação
- Campos obrigatórios condicionam o avanço; as etapas anteriores continuam editáveis.
- Prévia de 12 arquivos Markdown com status de rascunho, IDs de requisitos e mapeamentos pendentes explícitos.
- A exportação ZIP contém só caminhos fixos e seguros e o texto digitado pela pessoa.
- Interface em PT/EN/ES; os documentos gerados usam títulos em inglês e preservam o texto digitado.
- Preferências de consentimento existentes respeitadas; nenhum dado do projeto é transmitido.
- Compatível com a exportação estática em /spection.

## ADR
Usar estado local do React e JSZip, sem APIs de servidor. A documentação gerada é uma estrutura inicial, não software validado nem projeto automático por IA.

## Verificação
Build/verificação de tipos, navegação no assistente pelo navegador, conteúdo do ZIP, verificações em celular e por teclado. Nenhuma execução bem-sucedida é afirmada.
