# Fundamentos de segurança

Conhecimento de base para a skill `vulnerability-analysis`.

## Conceitos

- **Vulnerabilidade:** uma fraqueza em código, configuração ou processo que pode ser explorada. Exemplo: consulta SQL montada juntando texto digitado.
- **Ameaça:** quem ou o que pode explorar a fraqueza (atacante externo, funcionário malicioso, malware, erro humano).
- **Risco:** a chance de uma ameaça explorar uma vulnerabilidade, combinada com o dano que isso causaria. Sem ameaça ou sem impacto, o risco é baixo.
- **Exploração:** o ato de usar a vulnerabilidade para obter algo que não deveria ser possível.
- **Mitigação:** ação que reduz o risco (corrigir, isolar, monitorar).

Relação resumida: **risco = probabilidade × impacto**.

## Tríade CIA

- **Confidencialidade:** só quem deve ver, vê. Perda: vazamento de dados.
- **Integridade:** os dados não são alterados sem autorização. Perda: adulteração de registros.
- **Disponibilidade:** o sistema funciona quando precisa. Perda: queda de serviço, ransomware.

Ao avaliar impacto, pergunte qual das três é afetada.

## Impacto, probabilidade e severidade

| Nível | Impacto | Probabilidade |
|---|---|---|
| Baixo | Efeito pequeno, sem dados sensíveis | Exige condições raras |
| Médio | Dados ou serviço parcialmente afetados | Possível com esforço moderado |
| Alto | Dados sensíveis ou serviço principal afetados | Fácil de explorar |
| Crítico | Controle total, vazamento em massa | Fácil e já exposto à internet |

A severidade combina os dois e muda com o contexto (laboratório isolado x produção exposta).

## Boas práticas

- Valide e trate toda entrada do usuário. Use consultas parametrizadas, nunca concatenação de SQL.
- Menor privilégio: cada usuário e serviço só com o acesso necessário.
- Guarde senhas com hash forte e salt (bcrypt, scrypt, argon2), nunca em texto puro.
- Mantenha sistemas e dependências atualizados.
- Exponha na internet só o necessário; use firewall e feche portas sem uso.
- Prefira autenticação por chave e MFA para acesso administrativo.
- Registre logs e monitore tentativas suspeitas.
- Faça backups e teste a restauração.
- Não deixe segredos (senhas, tokens) no código ou no repositório.
- Teste só ambientes seus ou autorizados.

## Referências para conferir

- OWASP Top 10: https://owasp.org/www-project-top-ten/
- MITRE ATT&CK: https://attack.mitre.org/
- CWE: https://cwe.mitre.org/
- NVD (CVEs): https://nvd.nist.gov/
