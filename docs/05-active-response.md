# 05 — Active Response

## Objetivo

Validar a capacidade do Wazuh de reagir automaticamente a eventos suspeitos, reduzindo a janela de exposição do ambiente monitorado.

## Fluxo validado

```text
Evento suspeito
    ↓
Wazuh Agent coleta logs no LAB-WEB
    ↓
Wazuh Manager correlaciona eventos
    ↓
Regra customizada classifica severidade
    ↓
Alerta é gerado
    ↓
E-mail é enviado em tempo real
    ↓
Active Response aciona bloqueio
    ↓
IP de origem é bloqueado
```

## Mecanismos utilizados

- Wazuh Active Response
- firewall-drop do Wazuh
- fail2ban como apoio
- validação por tentativa de novo acesso SSH

## Validação

A resposta foi considerada validada quando:

- o IP de origem apareceu bloqueado no firewall;
- nova tentativa SSH falhou;
- o Wazuh gerou alerta;
- o e-mail de alerta foi enviado em tempo real.

## Observação

Os nomes de hosts e IPs reais não são publicados. O repositório utiliza nomes representativos/sanitizados.
