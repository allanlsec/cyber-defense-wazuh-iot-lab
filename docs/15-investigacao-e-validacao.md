# Investigação SOC e validação da contenção

## 1. Hipótese e evidências

Uma conta SSH inexistente e tentativas malsucedidas de uma mesma origem podem indicar reconhecimento de credenciais. Um evento isolado pode representar erro legítimo. Uma resposta excessiva pode indisponibilizar serviços para usuários autorizados.

| Pergunta de análise | Evidência | Decisão |
|---|---|---|
| Qual serviço recebeu a conexão? | OpenSSH ou Nginx; porta do destino | Separar rede, aplicação e autenticação |
| Qual origem gerou a atividade? | Campo `srcip` extraído pelo decoder | Correlacionar origens iguais; investigar se ausente |
| A frequência supera a política? | Eventos dentro de uma janela de 120 s | Analisar regra 100032 e contexto |
| A origem deve ser excluída? | Allowlist de administração e endereços de infraestrutura | Preservar a conectividade administrativa |
| O bloqueio foi aplicado? | Alerta, log da resposta e regra efetiva no host | Confirmar contenção |
| A resposta encerrou corretamente? | Expiração, unban, verificação de serviço | Encerrar o incidente |

## 2. Coleta de evidências

No IOT-LAB, com autorização local e acesso por console, identifique o mecanismo de log:
```bash
sudo systemctl status ssh --no-pager
sudo journalctl -u ssh --since '-15 minutes' --no-pager
sudo nginx -t
sudo journalctl -u wazuh-agent --since '-15 minutes' --no-pager
```
Caso exista `/var/log/auth.log`, consulte essa fonte em vez de duplicar a coleta. No WAZUH-LAB 4.x, verifique status e o fluxo de alertas:
```bash
sudo systemctl status wazuh-manager --no-pager
sudo tail -n 30 /var/ossec/logs/ossec.log
sudo tail -n 25 /var/ossec/logs/alerts/alerts.json
```
Ajuste o período para o horário da execução. Em dashboard, filtre por agente, regra 100031 ou 100032 e origem 192.168.77.10. Valide inicialmente com [logtest](https://documentation.wazuh.com/current/user-manual/ruleset/testing.html) e as [regras candidatas](../configs/wazuh/manager/local_rules.reviewed.xml).

## 3. Verificação de defesa

| Fase | Critério de aprovação |
|---|---|
| Antes | Serviço acessível a partir da origem de controle autorizada |
| Detecção | Aviso correlacionado contém agente, regra e IP coerentes |
| Contenção | Log de execução da resposta corresponde ao alerta e regra efetiva bloqueia somente a origem prevista |
| Controle | Administração permanece funcional |
| Expiração | Bloqueio temporário desaparece e o acesso autorizado volta |
| Encerramento | Evidências antes/depois, conclusão e custos de falso positivo registrados |

Verifique o backend efetivo (`sudo iptables -S` ou `sudo nft list ruleset`), o log de resposta do agente (`sudo tail -n 40 /var/ossec/logs/active-responses.log`) e `sudo fail2ban-client status sshd` quando pertinente. Execute apenas uma camada de contenção por rodada para isolar causalidade. Registre resultados em [modelo de teste](../tests/test-record.template.csv). Não faça flush do firewall.

## 4. Exercício reproduzível sem VMs

A [simulação de política](../demo/response-policy/README.md) valida sete condições lógicas. É uma referência para prever os resultados dos ensaios em VMs, não um teste do motor Wazuh. Compare sua execução com [resultados JSON](../demo/response-policy/results.json).

## 5. Relatório de incidente

Inclua: identificação do caso, horário UTC e fonte, ativo afetado, técnica MITRE, indicador de origem, evidência da regra, ação, evidência de recuperação, impacto e recomendação. Remova segredos e identificadores de terceiros antes da publicação. As métricas MTTD e MTTC exigem horários de um ensaio real com relógios sincronizados.
