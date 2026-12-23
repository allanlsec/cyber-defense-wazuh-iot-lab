# 07 — Troubleshooting

| Problema relatado | Hipótese | Investigação | Resultado histórico relatado |
|---|---|---|---|
| VMs não comunicavam | adaptadores/IPs incompatíveis | rede, endereçamento, rota e comunicação | reorganização no mesmo segmento permitiu coleta |
| Regras não geravam nível esperado | sintaxe, IDs, dependências | logtest, logs do manager, teste de evento simples e repetido | ajustes passaram a produzir alertas |
| Active Response inicialmente não bloqueava | associação regra/comando, srcip, firewall | alerta, log da ação, firewall, comparação com bloqueio manual | bloqueio e falha de acesso posterior |
| Eventos comuns confundidos com ataques | sobreposição de logs | comparar origem, horário, serviço, regra e baseline | testes incrementais e validação |
| Captura de câmera ausente | evidência não publicada | obter original autorizado ou preservar relato | réplica didática separada nesta edição |

## Comandos de diagnóstico (leitura)
- VMs: ip -br a; ip route; ss -lnt.
- IOT-LAB: sudo systemctl status wazuh-agent --no-pager; sudo journalctl -u ssh --since '-10 minutes'; sudo nginx -t.
- Manager 4.x: sudo systemctl status wazuh-manager --no-pager; sudo /var/ossec/bin/wazuh-logtest; sudo tail -n 40 /var/ossec/logs/ossec.log.
- Firewall: sudo iptables -S ou sudo nft list ruleset; sudo fail2ban-client status sshd.

Uma falha de conexão isolada não prova contenção: confira regra efetiva, IP e acesso legítimo. [Reprodução e reversão](13-reproducao.md).
