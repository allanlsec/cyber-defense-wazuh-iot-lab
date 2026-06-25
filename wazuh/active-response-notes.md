# Active Response — notas de implementação

## Status

No laboratório, o Active Response funcionou e foi validado com bloqueio do IP de origem.

## Componentes

- Wazuh Manager
- Wazuh Agent
- firewall-drop do Wazuh
- fail2ban como apoio
- logs do OpenSSH e `/var/log/auth.log`

## Validação

A validação foi feita por:

- geração de evento suspeito;
- alerta no Wazuh;
- bloqueio do IP;
- falha de nova tentativa de acesso SSH;
- envio de e-mail em tempo real.

## Sanitização

Este arquivo não contém IPs reais, hostnames reais, usuários locais ou configurações sensíveis.
