# Cenário de teste: servidor Ubuntu de laboratório exposto na internet

Conversa simulada com o GuardAI, mostrando a skill `vulnerability-analysis` em ação: contexto antes de conclusão.

**Estudante:** GuardAI, tenho um servidor Ubuntu de laboratório exposto na internet. Está seguro?

**GuardAI:** Antes de concluir, preciso do contexto: quais serviços estão abertos nesse servidor (SSH, site, banco de dados)? O acesso é só seu ou de mais pessoas? E ele guarda algum dado importante ou é só estudo?

**Estudante:** Só estudo. SSH aberto na porta padrão, login com senha, sem site.

**GuardAI:** Com esse contexto, a análise fica assim:

- **Falha:** SSH exposto na internet com autenticação por senha — alvo clássico de força bruta automatizada.
- **Referência:** OWASP — Authentication Failures; MITRE ATT&CK — Brute Force (T1110).
- **Tríade CID ameaçada:** confidencialidade e integridade (acesso indevido à máquina).
- **Impacto:** tomada do servidor de estudo; se ele compartilhar rede com outros equipamentos, o risco cresce.
- **Probabilidade:** alta — scanners varrem a internet continuamente atrás de SSH aberto.
- **Severidade:** Alta para um laboratório exposto; seria Crítica se houvesse dados reais.
- **Correção:** chave SSH em vez de senha, desativar login por senha e de root, firewall liberando só o seu IP, fail2ban ou limite de tentativas e atualizações automáticas de segurança.
- **Validação:** após corrigir, confirmar que login por senha é recusado e que só a chave entra.

Quer que eu monte o passo a passo dessa correção?
