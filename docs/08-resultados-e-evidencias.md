# 08 — Resultados e evidências

## Resultados obtidos

O projeto demonstrou a viabilidade de usar Wazuh SIEM/XDR em um laboratório virtualizado para detectar e mitigar eventos suspeitos em um cenário residencial/IoT simulado.

Resultados principais:

- agente Wazuh ativo e conectado;
- monitoramento de logs do servidor;
- detecção de tentativas de login inválidas;
- detecção de brute force controlado;
- detecção de varredura de portas;
- geração de alertas;
- envio de e-mail em tempo real;
- bloqueio automático do IP de origem via Active Response/firewall-drop;
- validação por tentativa de novo acesso SSH.

## Evidências atuais

Este repositório contém uma evidência visual sanitizada do ambiente virtualizado:

```text
screenshots/virtualbox-lab-vms-sanitized.png
```

## Evidências pendentes

As evidências abaixo podem ser adicionadas em versões futuras:

- print do Wazuh com alerta;
- print do e-mail recebido;
- print do Active Response/bloqueio;
- trecho sanitizado de `/var/log/auth.log`;
- trecho sanitizado de `alerts.log`;
- print do agente Wazuh conectado com IP/hostname ocultados.

## Regras de sanitização

Antes de publicar qualquer evidência:

- remover IPs reais;
- remover nomes reais de VMs;
- remover usuários locais;
- remover e-mails;
- remover tokens;
- remover caminhos internos;
- remover hostname do host;
- remover qualquer dado que identifique a rede residencial.
