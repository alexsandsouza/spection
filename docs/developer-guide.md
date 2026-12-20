# Guia do desenvolvedor - Acelere a entrega de software com o SPECTION

## Instalação e primeiro projeto

Instale o Git e o Python 3.10 ou mais recente. No terminal:

```bash
git clone https://github.com/alexsandsouza/spection.git
cd spection
python kit/spection.py init meu-app --lang pt-BR
python kit/spection.py feature meu-app login-da-conta
python kit/spection.py doctor meu-app
python kit/spection.py check meu-app
```

A CLI não exige chave de API. Ela gera documentos locais, não código da aplicação. Abra `meu-app` no seu editor e entregue o AGENTS.md e os arquivos relevantes do projeto ao assistente de código que você escolher. As skills ficam no repositório do SPECTION; entregue o SKILL.md relevante de forma explícita se o seu agente não as encontrar sozinho.

## Cenário prático: agendamento de atendimentos

1. **Descobrir:** entreviste a recepção e os clientes; registre no Product Brief os conflitos de agenda e os resultados esperados.
2. **Especificar:** RF-001: o cliente solicita um horário disponível. RF-002: agendamentos sobrepostos são recusados. RNF-001: defina com os interessados uma meta mensurável de tempo de resposta.
3. **Projetar:** HLD: navegador, API e banco de dados transacional. ADR: usar restrições no banco de dados em vez de depender de validações no navegador. LLD: definir o endpoint de agendamento, a autorização, a resposta de conflito e o comportamento da transação.
4. **Planejar:** FEAT-001 liga RF-001/RF-002; AC-001 aceita um horário disponível; AC-002 recusa conflitos simultâneos; TASK-001 implementa a restrição de dados; TASK-002 testa a concorrência.
5. **Construir:** peça ao agente uma alteração mínima em uma branch. Revise o código e rode os testes de unidade e de integração da stack escolhida.
6. **Verificar:** registre o comando, o ambiente, o resultado real e o commit. Marque um critério como verificado só quando houver evidência.
7. **Entregar:** revise privacidade, backup, migração, rollback e monitoramento. Obtenha aprovação explícita.

## Exemplo de prompt para o seu agente

> Leia o AGENTS.md, docs/prd.md, docs/hld.md, docs/lld.md e a spec da funcionalidade ativa. Reescreva com suas palavras o objetivo, as premissas e os critérios de aceitação. Proponha o menor plano de implementação, com os IDs dos requisitos, os testes e os cuidados de segurança. Não altere arquivos sem relação com a tarefa e não faça implantação. Depois de implementar, rode as verificações aplicáveis e informe os resultados exatos, os riscos restantes e as mudanças na documentação.

## Como o SPECTION pode acelerar o trabalho

- Menos repetição de contexto, com especificações e skills estáveis e versionadas.
- Menos retrabalho, resolvendo ambiguidades antes de implementar.
- Divisão em tarefas pequenas e paralelizáveis, só depois de conhecer as dependências.
- Geração de rascunhos, casos de teste e listas de revisão; as pessoas validam o resultado.
- Automação das verificações repetíveis na CI e reaproveitamento das decisões de arquitetura.

Meça antes de afirmar que melhorou: tempo do requisito aceito até a entrega, horas de revisão e retrabalho, defeitos que escaparam, taxa de falha de mudanças, frequência de implantação e custo por funcionalidade entregue. Compare trabalhos equivalentes contra uma linha de base. Não há ganho de velocidade garantido.

## Projetos existentes

Comece em um diretório separado; levante as interfaces, testes, dependências e arquitetura atuais. Copie só modelos revisados, preserve as convenções existentes e introduza o SPECTION aos poucos, em torno de uma funcionalidade. Nunca sobrescreva arquivos existentes sem olhar.
