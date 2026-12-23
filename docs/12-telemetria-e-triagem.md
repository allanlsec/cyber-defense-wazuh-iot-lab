# 12 — Telemetria e triagem SOC

| Fonte | Dados úteis | Limite |
|---|---|---|
| OpenSSH/auth.log/journal | falha, conta fictícia, origem, horário | um evento não comprova brute force |
| Nginx access/error | requisição, status, origem | não sensor completo de scan TCP |
| Wazuh alerts.json (4.x) | rule.id, rule.level, agent.name, data.srcip | validar campo e versão |
| active-responses.log | execução do comando | não prova enforcement isoladamente |
| Fail2Ban/firewall | jail, regra, ban/unban | camadas podem sobrepor bloqueio |

Consultas conceituais para dashboard 4.x (adaptar campos à versão):
- rule.id:100032
- rule.groups:authentication_failed
- data.srcip:"192.168.77.10"
- agent.name:"IOT-LAB"

Ajuste janela temporal, compare baseline, evento inicial, correlação, decisão e recuperação. Confirme escopo, fonte e destino; valide origem e confiança, classifique, verifique alerta e impacto, registre conclusão. Sem srcip, mantenha alerta em investigação. Não encaminhe logs brutos a serviços externos.

[Wazuh log collection](https://documentation.wazuh.com/current/user-manual/capabilities/log-data-collection/index.html) · [Nginx logging](https://nginx.org/en/docs/http/ngx_http_log_module.html).

A extensão didática de câmera gera [JSONL offline](../demo/iot-camera/iot-demo-events.jsonl); os [IDs candidatos 100100–100104](../configs/wazuh/manager/iot-demo-rules.example.xml) não são alertas históricos e não foram executados no Wazuh. Não acionar contenção com esses eventos.
