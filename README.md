# Cyber Defense | IoT Detection & Response Lab

**Detecção inteligente: mitigação de ataques cibernéticos em IoT**

Projeto acadêmico de Defesa Cibernética, Faculdade Impacta (2026). Portfólio de Allan Lopes da Silva, desenvolvido a partir de um trabalho em equipe.

A proposta integra segurança de dispositivos IoT, testes de rede, engenharia de detecção, monitoramento SIEM/XDR e resposta a incidentes. A demonstração segue o ciclo de um incidente: exposição de um dispositivo, impacto sobre dados e interface administrativa, hardening, detecção de novas tentativas e contenção.

![Arquitetura do laboratório](diagrams/architecture.png)

**[Apresentação do TCC](academic/tcc-sanitizado.pdf) | [Arquitetura técnica](diagrams/arquitetura-lab.pdf) | [Guia de reprodução](docs/13-reproducao.md)**

## O projeto

| Etapa | Cenário | Tecnologias e controles |
|---|---|---|
| Exposição | Descoberta de serviços e interface administrativa | Shodan, inventário de ativos |
| Impacto | Exfiltração simulada e defacement do painel | Réplica local de câmera, Python, SHA-256 |
| Hardening | Redução da superfície de ataque | Firmware, credenciais, segmentação, NISTIR 8259A |
| Emulação | Varredura de portas e falhas de autenticação SSH | Nmap, Hydra, OpenSSH |
| Detecção | Coleta, regras e correlação de eventos | Wazuh Agent, Manager, Nginx |
| Resposta | Bloqueio temporário, verificação e recuperação | Wazuh Active Response, Fail2Ban, firewall |

![Fluxo da demonstração](diagrams/two-stage-demo.png)

## Arquitetura

| VM | IP de laboratório | Papel |
|---|---|---|
| KALI-LAB | 192.168.77.10/24 | Estação de testes |
| IOT-LAB | 192.168.77.20/24 | Ubuntu, Nginx, OpenSSH, agente Wazuh e controles de host |
| WAZUH-LAB | 192.168.77.30/24 | Manager, correlação, dashboard e alertas |

A rede virtual de reprodução é uma Internal Network dedicada. O painel de câmera representa uma etapa independente; o agente está instalado no servidor Linux. Veja [arquitetura e fluxos](docs/02-arquitetura.md).

## Demonstração de impacto IoT

![Painel administrativo antes e após o defacement](demo/iot-camera/panel-comparison.png)

O exercício local cria três registros de teste, realiza uma cópia de 419 bytes e altera a interface administrativa do painel. A verificação SHA-256 confirma que a cópia preservou o conteúdo, a alteração modificou o arquivo e a restauração devolveu o estado inicial. Veja [demonstração](docs/11-demonstracao-iot.md) e [dados e métricas](demo/iot-camera/metrics.json).

## Detecção e resposta

![Evento SSH inválido no dashboard Wazuh](screenshots/wazuh-ssh-events-sanitized.png)

O laboratório correlaciona eventos de autenticação por origem, com uma política de teste de cinco falhas em 120 segundos e bloqueio temporário de 300 segundos. Eventos de rede e aplicação são tratados separadamente; um alerta de erro web não comprova varredura. A decisão de contenção exige validação do IP, allowlist, evento e regra efetiva no host.

| Recurso | Documentação |
|---|---|
| Reconhecimento e autenticação | [Nmap](scripts/reconnaissance/nmap-lab.sh), [Hydra](scripts/attack-simulation/hydra-ssh-lab.sh) |
| Fontes de log e triagem | [Procedimento SOC](docs/12-telemetria-e-triagem.md) |
| Engenharia de detecção | [Regras originais](wazuh/local_rules.example.xml), [regras propostas](configs/wazuh/manager/local_rules.reviewed.xml), [análise](docs/06-regras-wazuh.md) |
| Contenção e defesa | [Active Response](configs/wazuh/manager/active-response.example.xml), [Fail2Ban](configs/fail2ban/sshd.local.example), [rollback](docs/05-active-response.md) |
| Validação de incidente | [Runbook SOC](docs/15-investigacao-e-validacao.md), [checklist IoT](docs/16-hardening-iot.md) |
| Conhecimento de ameaças | [MITRE ATT&CK](docs/14-mitre-attack.md) |

## Reproduzir os exercícios

Python 3, na raiz do repositório:

```bash
python3 scripts/demo/reconstruct-camera.py --output ./local-demo
python3 scripts/demo/simulate-response-policy.py --output ./policy-run
python3 scripts/validation/check-repository.py
```

O modelo de política verifica sete condições, incluindo correlação por IP, bloqueio, expiração, acesso de gestão e controles negativos. [Resultados](demo/response-policy/results.json).

Para ensaios nas VMs, siga a [preparação](docs/13-reproducao.md), o [plano de testes](tests/test-plan.md) e o [escopo autorizado](docs/09-seguranca-e-etica.md). A resposta ativa e a jail estão desabilitadas por padrão até a validação dos controles.

## Evidências e documentação

Os registros do TCC incluem as três VMs, seis regras de exemplo e captura de falha SSH no Wazuh. As demonstrações de painel e política são exercícios reproduzíveis desta edição. Os testes ao vivo da configuração revisada e as métricas de eficácia permanecem no plano de validação. Essa distinção é documentada no [inventário de evidências](evidence/README.md).

- [Relatório técnico](reports/relatorio-tecnico-resumido.md)
- [Resultados e critérios de aceitação](docs/08-resultados-e-evidencias.md)
- [Roadmap](docs/10-proximos-passos.md)
- [Referências técnicas oficiais](docs/references.md)

[SECURITY](SECURITY.md) | [NOTICE](NOTICE.md) | [CHANGELOG](CHANGELOG.md)
