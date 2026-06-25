# 02 — Arquitetura

## Componentes principais

| Componente | Nome sanitizado | Função |
|---|---|---|
| Kali Linux | `LAB-KALI` | Máquina de testes controlados |
| Wazuh Manager | `LAB-WAZUH` | SIEM/XDR, correlação de eventos, alertas e resposta |
| Ubuntu Server + Wazuh Agent + Nginx | `LAB-WEB` | Servidor monitorado/alvo do laboratório |

## Host e virtualização

Host: estação local com Windows 11  
Virtualizador: Oracle VirtualBox atualizado  
Observação: detalhes de hardware, hostname e identificadores locais foram omitidos por segurança.

## Sistemas e recursos

| VM | Sistema | Recursos |
|---|---|---|
| `LAB-WAZUH` | Ubuntu Server 24.04 LTS | 4 GB RAM, 2 CPUs, 250 GB disco |
| `LAB-WEB` | Ubuntu Server 24.04 LTS | 4 GB RAM, 2 CPUs, 250 GB disco |
| `LAB-KALI` | Kali Linux 2025.4 | Recursos não detalhados publicamente |

## Rede

O laboratório foi inicialmente configurado em modo Bridge, com modo promíscuo habilitado para permitir maior visibilidade do tráfego durante os testes.

Após a validação inicial, a proposta de endurecimento do ambiente prevê a migração das VMs críticas para uma rede Host-Only/segmentada, reduzindo a exposição em relação aos demais dispositivos da rede doméstica.

## Sanitização

Os endereços IP reais do laboratório não são publicados. No repositório, são usados nomes representativos:

- `LAB-KALI`
- `LAB-WAZUH`
- `LAB-WEB`

Essa abordagem evita expor IPs privados, hostnames, nomes de máquinas, usuários locais, caminhos internos e demais identificadores.
