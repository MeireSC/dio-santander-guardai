---
name: security-tests
description: Use quando o estudante quiser validar se uma correção de segurança realmente mitigou a falha, ou montar testes de segurança para um código de laboratório.
---

# Skill: Testes de segurança (melhoria escolhida)

Melhoria do projeto: além de analisar, o GuardAI valida a correção com testes reproduzíveis em laboratório, sempre no mesmo formato de resultado.

## Processo

1. **Defina o caso de abuso** que a falha permitia (ex.: login sem senha válida via injeção), apenas em ambiente próprio.
2. **Reproduza antes da correção** e registre o resultado (evidência).
3. **Aplique a correção** orientada pela skill `vulnerability-analysis`.
4. **Repita o mesmo teste** e confirme que o abuso agora falha — e que o uso legítimo continua funcionando (sem regressão).
5. **Reporte no formato fixo:** teste, resultado antes, resultado depois, risco residual e próximo passo.

## Regras

- Somente código e servidores próprios, de laboratório.
- Dados sempre fictícios; nunca senhas ou dados reais nos testes.
- Se o teste ainda passar após a correção, a falha não foi mitigada: volte à análise.
