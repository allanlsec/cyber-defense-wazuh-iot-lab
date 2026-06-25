# 01 — Visão geral

## Título

**Detecção Inteligente: Mitigação de Ataques Cibernéticos em IoT**

## Contexto

Dispositivos inteligentes, como câmeras IP, assistentes virtuais, smart TVs e fechaduras conectadas, estão cada vez mais presentes em ambientes residenciais. Com isso, a segurança da informação deixa de estar limitada apenas a computadores e celulares e passa a envolver uma rede maior de dispositivos interconectados.

Muitos dispositivos IoT ainda são usados com configurações padrão, senhas fracas, ausência de atualizações e baixa visibilidade sobre eventos suspeitos. Esse cenário aumenta a superfície de ataque e pode permitir que um dispositivo comprometido seja usado como ponto de entrada para movimentação lateral na rede.

## Objetivo

Construir e documentar uma prova de conceito em ambiente controlado para demonstrar a detecção e mitigação de ataques cibernéticos em um cenário residencial/IoT simulado.

O laboratório utiliza Wazuh SIEM/XDR para monitoramento, correlação de eventos, geração de alertas, envio de e-mail em tempo real e resposta ativa com bloqueio de IP.

## Escopo

Incluído no escopo:

- laboratório virtualizado;
- simulação controlada de tentativas de autenticação SSH inválidas;
- brute force SSH controlado;
- varredura de portas com Nmap;
- monitoramento de Nginx, OpenSSH, syslog e `/var/log/auth.log`;
- regras customizadas no Wazuh;
- Active Response com firewall-drop;
- apoio de fail2ban;
- documentação de dificuldades e resultados.

Fora do escopo atual:

- ataque contra terceiros;
- coleta de tráfego real externo;
- exfiltração prática de dados;
- backdoor funcional;
- DoS prático;
- integração n8n implementada;
- módulo de análise de CVEs em produção.
