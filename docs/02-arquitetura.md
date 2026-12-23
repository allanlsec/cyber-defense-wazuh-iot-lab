# Arquitetura e endereçamento

![Arquitetura](../diagrams/architecture.png)

| VM | Sistema | Papel |
|---|---|---|
| KALI-LAB | Kali Linux | Nmap e Hydra |
| IOT-LAB | Ubuntu Server 24.04 LTS | Nginx, OpenSSH, Wazuh Agent, firewall, Fail2Ban |
| WAZUH-LAB | Ubuntu Server 24.04 LTS | Wazuh Manager, correlação e alertas |

## Rede de referência para reprodução

| Nó | Endereço |
|---|---|
| KALI-LAB | 192.168.77.10/24 |
| IOT-LAB | 192.168.77.20/24 |
| WAZUH-LAB | 192.168.77.30/24 |

Use uma Internal Network dedicada no VirtualBox. Confirme que a faixa não coincide com outra rede em uso. O modo Host-Only pode servir a uma interface administrativa separada, sem encaminhamento externo. Instalações e atualizações podem ocorrer em fase de manutenção antes de isolar a rede.

| Fluxo | Porta/rede | Função |
|---|---|---|
| KALI-LAB para IOT-LAB | TCP 22, 80, 443 quando habilitado | Testes de rede e autenticação |
| IOT-LAB para WAZUH-LAB | TCP 1514 | Comunicação do agente |
| IOT-LAB para WAZUH-LAB | TCP 1515 quando usado | Registro do agente |
| Manager para agente | Canal do agente | Active Response |
| Operador SOC | Interface administrativa autorizada | Dashboard, triagem e recuperação |

O painel de câmera é uma réplica independente e não requer agente. O endereçamento acima é o plano de reprodução, não uma exportação das configurações originais. A topologia histórica menciona NAT e, no início, Bridge; não há registro conclusivo do modo final. A versão histórica dos componentes Wazuh não foi registrada.

**Referências:** [VirtualBox](https://www.virtualbox.org/manual/ch06.html), [Wazuh](https://documentation.wazuh.com/), [arquitetura em PDF](../diagrams/arquitetura-lab.pdf).
