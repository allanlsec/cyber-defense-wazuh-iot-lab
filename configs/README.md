# Configurações candidatas

Fragmentos independentes para Wazuh clássico 4.x, Nginx, OpenSSH e Fail2Ban. Não representam exportação histórica. Não copiar por cima de arquivos existentes. Faça backup e valide sintaxe e compatibilidade; ative resposta automática após ensaios sem bloqueio.

- [Wazuh manager — regras](wazuh/manager/local_rules.reviewed.xml), [Active Response](wazuh/manager/active-response.example.xml), [e-mail](wazuh/manager/email.example.xml)
- [Agent — log collection](wazuh/agent/localfile.example.xml)
- [Fail2Ban](fail2ban/sshd.local.example) · [Nginx](nginx/lab-site.conf.example) · [SSH](ssh/sshd-hardening.example)
- [Runbook](../docs/13-reproducao.md)

Extensão opcional: [regras de eventos sintéticos de câmera](wazuh/manager/iot-demo-rules.example.xml) e [localfile JSONL](wazuh/agent/iot-demo-localfile.example.xml). Não implementada no TCC; candidata para validação posterior.
