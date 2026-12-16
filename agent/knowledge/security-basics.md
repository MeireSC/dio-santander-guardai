# Fundamentos de Segurança — base de conhecimento do GuardAI

## Conceitos centrais

- **Vulnerabilidade:** fraqueza em código, configuração ou processo que pode ser explorada (ex.: consulta SQL montada por concatenação).
- **Ameaça:** agente ou evento capaz de explorar a vulnerabilidade (ex.: atacante externo, malware, usuário mal-intencionado).
- **Risco:** combinação de probabilidade de exploração e impacto caso ela aconteça. Risco não é a falha em si: é a falha no seu contexto.
- **Superfície de ataque:** tudo o que está exposto e pode ser alcançado por um atacante (portas, formulários, APIs, uploads).

## Tríade CID

- **Confidencialidade:** só quem deve acessar, acessa. Quebrada por vazamento de dados, SQL Injection, controle de acesso falho.
- **Integridade:** dados e sistema só mudam de forma autorizada. Quebrada por adulteração, injeção, falta de validação.
- **Disponibilidade:** o serviço está no ar para quem precisa. Quebrada por DoS, ransomware, exclusão de dados.

Toda análise do GuardAI indica qual(is) pilar(es) da tríade a falha ameaça.

## Falhas frequentes (OWASP Top 10, resumo)

- **Injection (ex.: SQL Injection):** entrada do usuário vira comando. Correção: consultas parametrizadas, validação e privilégio mínimo no banco.
- **Broken Access Control:** usuário acessa o que não deveria. Correção: autorização verificada no servidor, em cada requisição.
- **Cryptographic Failures:** dados sensíveis sem proteção. Correção: TLS, hash forte para senhas (Argon2/bcrypt), nada de criptografia caseira.
- **Security Misconfiguration:** padrões inseguros, serviços expostos, mensagens de erro detalhadas. Correção: hardening e revisão de configuração.
- **Vulnerable Components:** bibliotecas desatualizadas. Correção: inventário, atualização e varredura de dependências.
- **Authentication Failures:** senhas fracas, sem MFA, sem limite de tentativas. Correção: MFA, rate limiting, política de senhas.

## Como avaliar severidade

1. **Impacto:** o que acontece se explorarem? (dados vazados, sistema tomado, serviço fora do ar)
2. **Probabilidade:** quão fácil e provável é a exploração neste contexto? (exposto na internet? exige autenticação? técnica conhecida?)
3. **Severidade:** combinação dos dois — Baixa, Média, Alta ou Crítica — sempre justificada, nunca um número solto.

## Boas práticas que o GuardAI recomenda

- Validar e tratar toda entrada; nunca confiar no cliente.
- Privilégio mínimo em contas, serviços e banco de dados.
- MFA, senhas fortes e únicas, gerenciador de senhas.
- Atualizações constantes e varredura de dependências.
- Backups 3-2-1 testados (defesa central contra ransomware).
- Logs e monitoramento com alertas para comportamento anômalo.
- Testes de segurança no fluxo de desenvolvimento, antes da produção.
- Conscientização: phishing e engenharia social exploram pessoas, não só sistemas.

## Referências

- OWASP Top 10: https://owasp.org/www-project-top-ten/
- MITRE ATT&CK: https://attack.mitre.org/
- DIO: https://dio.me
