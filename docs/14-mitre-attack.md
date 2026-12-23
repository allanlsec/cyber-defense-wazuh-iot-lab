# 14 — MITRE ATT&CK: mapeamento contextual

ATT&CK Enterprise serve como linguagem analítica; não representa validação integral de cobertura IoT.

| Ação | Técnica | Interpretação |
|---|---|---|
| Consulta a índice de exposição | [T1596 — Search Open Technical Databases](https://attack.mitre.org/techniques/T1596/) | contextual, não scan próprio |
| Varredura interna de serviços | [T1046 — Network Service Discovery](https://attack.mitre.org/techniques/T1046/) | Nmap |
| Reconhecimento ativo pré-comprometimento | [T1595 — Active Scanning](https://attack.mitre.org/techniques/T1595/) | depende da fase |
| Risco de senha padrão | [T1078.001 — Default Accounts](https://attack.mitre.org/techniques/T1078/001/) | hipótese de risco, método histórico não evidenciado |
| Tentativas de senha | [T1110.001 — Password Guessing](https://attack.mitre.org/techniques/T1110/001/) | SSH controlado |
| Retirada sintética de dados | [T1005 — Data from Local System](https://attack.mitre.org/techniques/T1005/) | analogia de coleta; canal de exfiltração não comprovado |
| Deface de painel privado | [T1491.001 — Internal Defacement](https://attack.mitre.org/techniques/T1491/001/) | analogia; T1491.002 apenas caso superfície externa comprovada |

Não atribuir T1041 (exfiltração via C2) sem prova do canal. Resposta ativa é controle defensivo, não técnica ofensiva ATT&CK.
