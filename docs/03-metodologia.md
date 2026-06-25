# 03 — Metodologia

## Abordagem

O projeto foi conduzido como uma prova de conceito em laboratório virtualizado. O objetivo não foi atacar sistemas reais, mas sim validar um fluxo defensivo de detecção e resposta em ambiente próprio e controlado.

## Etapas

1. Criação das VMs no VirtualBox.
2. Configuração da rede do laboratório.
3. Instalação do Wazuh Manager.
4. Configuração do servidor monitorado com Wazuh Agent, Nginx e OpenSSH.
5. Validação de comunicação entre agente e manager.
6. Geração de eventos controlados a partir do Kali Linux.
7. Análise dos logs coletados.
8. Ajuste de regras customizadas.
9. Configuração e validação do Active Response.
10. Teste de envio de e-mail em tempo real.
11. Registro das dificuldades técnicas e resultados.

## Fontes de log

- `/var/log/auth.log`
- syslog
- logs do OpenSSH
- logs do Nginx
- alertas do Wazuh

## Critérios de validação

O fluxo foi considerado funcional quando:

- o evento suspeito era gerado no ambiente controlado;
- o Wazuh Agent coletava o log;
- o Wazuh Manager correlacionava o evento;
- o alerta era gerado;
- o e-mail era enviado em tempo real;
- o mecanismo de resposta bloqueava o IP de origem;
- nova tentativa de acesso SSH falhava após o bloqueio.
