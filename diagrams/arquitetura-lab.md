# Diagrama de arquitetura do laboratório

```mermaid
flowchart LR
    KALI[LAB-KALI<br/>Kali Linux 2025.4<br/>Testes controlados] -->|Eventos controlados:<br/>SSH inválido, brute force, varredura| WEB[LAB-WEB<br/>Ubuntu Server 24.04 LTS<br/>Nginx + OpenSSH + Wazuh Agent]

    WEB -->|Logs:<br/>auth.log, syslog, Nginx| WAZUH[LAB-WAZUH<br/>Ubuntu Server 24.04 LTS<br/>Wazuh Manager]

    WAZUH -->|Correlação de eventos<br/>Regras customizadas| ALERTA[Alerta Wazuh]
    WAZUH -->|E-mail em tempo real| EMAIL[Notificação por e-mail]
    WAZUH -->|Active Response<br/>firewall-drop| BLOCK[Bloqueio do IP de origem]
    BLOCK --> WEB

    subgraph LAB[Laboratório virtualizado em VirtualBox]
        KALI
        WEB
        WAZUH
    end
```

## Observações

- Os nomes são sanitizados.
- IPs reais não são publicados.
- O laboratório foi inicialmente validado em Bridge/promiscuous mode.
- A proposta de endurecimento prevê migração das VMs críticas para rede Host-Only/segmentada.
