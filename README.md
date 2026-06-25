# Detecção Inteligente: Mitigação de Ataques Cibernéticos em IoT

> Laboratório acadêmico de defesa cibernética com Wazuh SIEM/XDR, Active Response, Linux, VirtualBox e simulação controlada de ataques em ambiente IoT.

## Visão geral

Este repositório documenta um projeto acadêmico desenvolvido como **TCC + portfólio técnico** no curso de **Defesa Cibernética — Faculdade Impacta**.

O objetivo é demonstrar, em ambiente controlado, como um laboratório virtualizado pode simular um cenário residencial/IoT vulnerável e validar a detecção e mitigação de eventos suspeitos usando **Wazuh SIEM/XDR**, **Wazuh Agent**, **Active Response**, **firewall-drop**, **fail2ban**, **Linux**, **Nginx**, **OpenSSH** e **Kali Linux**.

O projeto aborda principalmente:

- detecção de tentativas de autenticação SSH inválidas;
- simulação controlada de brute force SSH;
- varredura de portas com Nmap;
- monitoramento de logs do sistema, Nginx, syslog e `/var/log/auth.log`;
- criação e ajuste de regras customizadas no Wazuh;
- resposta ativa com bloqueio de IP;
- envio de alerta por e-mail em tempo real;
- análise de limitações e melhorias futuras.

## Autor

**Allan Lopes da Silva**  
Curso: **Defesa Cibernética — Faculdade Impacta**

> Por decisão de publicação, este repositório é apresentado como portfólio individual. Dados pessoais, e-mails, identificadores internos, IPs reais e nomes reais das VMs foram omitidos ou sanitizados.

## Estrutura do repositório

```text
cyber-defense-wazuh-iot-lab/
│
├── README.md
├── NOTICE.md
├── .gitignore
│
├── docs/
│   ├── 01-visao-geral.md
│   ├── 02-arquitetura.md
│   ├── 03-metodologia.md
│   ├── 04-cenarios-de-teste.md
│   ├── 05-active-response.md
│   ├── 06-regras-wazuh.md
│   ├── 07-dificuldades-e-solucoes.md
│   ├── 08-resultados-e-evidencias.md
│   ├── 09-seguranca-e-etica.md
│   ├── 10-proximos-passos.md
│   └── guia-publicacao-github.md
│
├── diagrams/
│   └── arquitetura-lab.md
│
├── wazuh/
│   ├── local_rules.example.xml
│   ├── active-response-notes.md
│   └── email-alerts-notes.md
│
├── scripts/
│   └── README.md
│
├── screenshots/
│   ├── README.md
│   └── virtualbox-lab-vms-sanitized.png
│
└── reports/
    └── relatorio-tecnico-resumido.md
```

## Arquitetura resumida

O laboratório foi montado com três máquinas virtuais principais:

| Componente | Nome público sanitizado | Função |
|---|---|---|
| Kali Linux | `LAB-KALI` | Máquina de testes controlados |
| Wazuh Manager | `LAB-WAZUH` | SIEM/XDR, correlação de eventos e alertas |
| Ubuntu Server + Wazuh Agent + Nginx | `LAB-WEB` | Servidor monitorado/alvo do laboratório |

**Host:** estação local com Windows 11  
**Virtualizador:** Oracle VirtualBox atualizado  
**Observação:** detalhes de hardware, hostname e identificadores locais foram omitidos por segurança.

## Rede do laboratório

O laboratório foi inicialmente configurado em **modo Bridge**, com **modo promíscuo habilitado** para permitir maior visibilidade do tráfego durante os testes.

Após a validação inicial, a proposta de endurecimento do ambiente prevê a migração das VMs críticas para uma rede **Host-Only/segmentada**, reduzindo a exposição em relação aos demais dispositivos da rede doméstica.

> Os endereços IP apresentados neste repositório são representativos/sanitizados. IPs reais, nomes internos e identificadores locais foram omitidos.

## Tecnologias utilizadas

| Tecnologia | Uso no projeto |
|---|---|
| Wazuh Manager | Correlação de eventos, alertas e resposta ativa |
| Wazuh Agent | Coleta de logs no servidor monitorado |
| Wazuh Active Response | Acionamento da resposta automatizada |
| firewall-drop | Bloqueio do IP de origem durante o incidente |
| fail2ban | Apoio à mitigação de tentativas repetidas de autenticação |
| Ubuntu Server 24.04 LTS | Sistema do manager e do servidor monitorado |
| Kali Linux 2025.4 | Máquina de testes controlados |
| Nginx | Serviço web monitorado |
| OpenSSH | Serviço usado nos testes de autenticação |
| VirtualBox | Virtualização do laboratório |
| syslog/auth.log | Fontes de logs para detecção de eventos |

## Cenários testados

- Tentativas de login SSH inválidas.
- Brute force SSH controlado em ambiente de laboratório.
- Varredura de portas com Nmap.
- Teste em serviço Nginx.
- Bloqueio automático de IP.
- Bloqueio manual para validação.
- Demonstração conceitual de riscos pós-comprometimento, como exfiltração/backdoor, **sem execução prática no escopo publicado**.

## Regras Wazuh

O repositório inclui um exemplo sanitizado de regras customizadas em:

```text
wazuh/local_rules.example.xml
```

As regras documentam detecção de varredura, eventos web suspeitos e brute force crítico.

## n8n

O **n8n não foi implementado no escopo atual do laboratório**. A ferramenta foi estudada em curso extracurricular e está prevista como melhoria futura para orquestração de alertas, registro de eventos, integração com planilhas e uso de IA para apoio à triagem de incidentes.

## Evidências

Este repositório já contém a estrutura inicial para evidências sanitizadas.

Evidências adicionais podem ser adicionadas posteriormente:

- alerta Wazuh de brute force;
- alerta de varredura;
- e-mail recebido em tempo real;
- validação de bloqueio por Active Response;
- trecho sanitizado de `/var/log/auth.log`;
- trecho sanitizado de `alerts.log`;
- print do agente Wazuh conectado.

Por segurança, todos os IPs, nomes internos, usuários e identificadores do laboratório devem ser removidos ou substituídos por nomes representativos antes da publicação.

## Aviso de segurança e ética

Este projeto foi desenvolvido exclusivamente para fins acadêmicos, defensivos e de aprendizagem, em ambiente próprio e controlado.

Não execute testes de ataque, varredura ou força bruta em redes, sistemas ou serviços de terceiros sem autorização formal.

## Licença

Este repositório está publicado **sem licença formal por enquanto**.

O conteúdo é disponibilizado para fins acadêmicos e de portfólio. A reutilização de conteúdo, documentação, imagens, regras e exemplos deve citar o autor. O material é destinado exclusivamente a estudo em ambiente controlado.
