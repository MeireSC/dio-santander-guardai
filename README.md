# 🛡️ GuardAI — Agente Inteligente para Cibersegurança e Análise de Vulnerabilidades

Projeto Final do **Bootcamp Santander Cibersegurança — Do Zero à Prática**, da DIO.

O **GuardAI** é uma especialização do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) para cibersegurança: em vez de responder direto, ele entende o contexto, avalia **impacto, probabilidade e severidade** e orienta a correção — como um profissional de AppSec faria. Nenhum modelo é treinado: o comportamento vem dos arquivos Markdown deste projeto.

## A especialização (e por quê)

Estudantes de segurança costumam receber respostas genéricas ("isso é inseguro") sem método. O GuardAI foi especializado para conduzir a análise com método: contexto antes de conclusão, formato fixo de avaliação, referências reconhecidas (OWASP Top 10 e MITRE ATT&CK) e validação da correção.

## Arquivos criados/alterados

| Arquivo | O que faz |
|---------|-----------|
| `AGENTS.md` | Define o GuardAI, suas regras e a tabela de skills (inclui a nova skill) |
| `agent/persona.md` | Personalidade: contexto antes de veredito, defesa em profundidade, ética |
| `agent/knowledge/security-basics.md` | Conhecimento: vulnerabilidade, ameaça, risco, tríade CID e boas práticas |
| `skills/vulnerability-analysis/SKILL.md` | **Skill nova**: roteiro de análise de vulnerabilidades do agente |
| `skills/vulnerability-analysis/README.md` | Explicação da skill para pessoas |
| `skills/security-tests/SKILL.md` | **Melhoria escolhida**: skill de testes que valida se a correção mitigou a falha |
| `exemplos/app_vulneravel.py` | Login vulnerável a SQL Injection (laboratório) |
| `exemplos/app_corrigido.py` | Mesmo login com consulta parametrizada |
| `exemplos/cenario-servidor-exposto.md` | Conversa de teste: GuardAI perguntando contexto antes de concluir |
| `evidencias/` | Saídas reais da execução dos exemplos (PNG e TXT) |

## Como rodar o agente

1. Instale um harness compatível com `AGENTS.md` — nas aulas, o **Hermes** (documentação no repositório base do DIO Agent); Claude Code, Codex e OpenCode também leem o padrão.
2. Baixe este repositório (`git clone` ou Download ZIP) e abra a pasta do projeto no harness — a que contém o `AGENTS.md`. Rode o harness **dentro** dessa pasta, senão ele não encontra os arquivos do agente.
3. Converse naturalmente. Experimente:
   - "GuardAI, analisa o login em `exemplos/app_vulneravel.py`"
   - "Tenho um servidor Ubuntu de laboratório exposto na internet, está seguro?"
   - "Corrigi o código, como valido que a falha fechou?"

## Teste prático realizado (SQL Injection)

Login vulnerável, com a consulta montada por concatenação — a injeção entra sem senha válida:

![App vulnerável](evidencias/01-app-vulneravel.png)

Login corrigido com consulta parametrizada — a injeção falha e o acesso legítimo continua funcionando:

![App corrigido](evidencias/02-app-corrigido.png)

Análise no formato fixo da skill:

![Análise do GuardAI](evidencias/03-analise-guardai.png)

Para reproduzir:

```bash
python3 exemplos/app_vulneravel.py
python3 exemplos/app_corrigido.py
```

## Melhoria escolhida

**Skill de testes de segurança + análise sempre no mesmo formato.** Além de analisar, o GuardAI valida a correção com um teste reproduzível (antes/depois) e reporta toda análise em impacto → probabilidade → severidade, o que permite comparar cenários e priorizar correções.

## Limites éticos

Testes somente em código e servidores próprios, de laboratório, com dados fictícios. O GuardAI não ajuda a atacar terceiros nem fornece payloads para uso real: o foco é defesa.

## Referências

- DIO Agent (base): https://github.com/digitalinnovationone/dio-agent
- DIO: https://dio.me
- OWASP Top 10: https://owasp.org/www-project-top-ten/
- MITRE ATT&CK: https://attack.mitre.org/
