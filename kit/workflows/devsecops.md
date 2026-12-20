# SPECTION DevSecOps

Use este perfil opcional em repositórios do GitHub que precisam de verificações repetíveis da cadeia de suprimentos. Escolha as verificações adicionais conforme o risco da mudança e guarde as evidências das verificações realmente executadas.

```bash
python kit/spection.py devsecops /caminho/do/projeto
python kit/spection.py devsecops /caminho/do/projeto --npm-dir . --npm-dir apps/web
```

Escolha um dos comandos. O Kit cria `.github/workflows/devsecops.yml` localmente e preserva um workflow já existente. Um `package-lock.json` na raiz ativa o npm audit por padrão. Opções `--npm-dir` repetidas escolhem diretórios específicos. Cada diretório precisa de um lockfile dentro do projeto. Revise o workflow gerado antes do commit.

| Quando | Controle | Evidência |
| --- | --- | --- |
| PR, push e CI manual | O Gitleaks varre o código e o intervalo de commits disponível. O npm audit verifica as dependências de execução nos workspaces escolhidos. | Achados com valores ocultos e status da CI. Alertas npm altos e críticos reprovam o job. |
| Revisão de segurança | Semgrep para verificação estática e Trivy para dependências e imagens candidatas. | Achados revisados e delimitados, com decisão e responsável. |
| Entrega de imagem | Syft para o SBOM e Cosign para assinar e verificar o digest com uma identidade aprovada. | SBOM, digest, assinatura e assinante verificado. |
| Homologação | Análise passiva do OWASP ZAP sobre tráfego de teste autorizado, local ou isolado, com dados sintéticos. | Achados dos fluxos exercitados. |

O Kit gera o workflow do Gitleaks e do npm. Rode ou configure as ferramentas adicionais à parte quando o projeto precisar. Use permissões só de leitura na CI para as verificações. Dê credenciais de publicação de pacotes e de implantação apenas aos jobs que precisam delas.

Se um segredo real for encontrado, revogue ou troque-o primeiro. Registre o caminho afetado, o commit, o escopo e a mitigação. Mantenha os valores fora de logs, relatórios e issues.
