# Relatório técnico resumido

## Projeto

**Detecção Inteligente: Mitigação de Ataques Cibernéticos em IoT**

## Autor

Allan Lopes da Silva  
Defesa Cibernética — Faculdade Impacta

## Resumo

O projeto apresenta uma prova de conceito em ambiente virtualizado para demonstrar a detecção e mitigação de ataques cibernéticos em um cenário residencial/IoT simulado.

A solução utiliza Wazuh SIEM/XDR para coleta e correlação de logs, regras customizadas para identificação de eventos suspeitos e Active Response para bloqueio automatizado de IPs durante incidentes.

## Problema

Ambientes domésticos com dispositivos IoT podem apresentar senhas fracas, configurações padrão e baixa visibilidade de eventos suspeitos. Isso amplia a superfície de ataque e dificulta a identificação precoce de comportamentos anômalos.

## Solução proposta

Criar um laboratório com três VMs principais:

- `LAB-KALI`: máquina de testes controlados;
- `LAB-WEB`: servidor monitorado com Nginx, OpenSSH e Wazuh Agent;
- `LAB-WAZUH`: Wazuh Manager para correlação, alertas e resposta.

## Resultados

Foram validados:

- comunicação entre as VMs;
- agente Wazuh ativo;
- detecção de autenticações inválidas;
- detecção de brute force controlado;
- detecção de varredura;
- regras customizadas;
- envio de e-mail em tempo real;
- resposta ativa com bloqueio de IP.

## Limitações

- DoS, exfiltração e backdoor foram tratados apenas como riscos conceituais, sem execução prática no escopo publicado.
- n8n foi estudado, mas não implementado no laboratório.
- módulo de análise de CVEs ficou como melhoria futura.
- evidências adicionais devem ser adicionadas em versão posterior.

## Conclusão

O laboratório demonstrou que ferramentas open source podem ser aplicadas em ambiente acadêmico e controlado para aumentar a visibilidade, detectar comportamentos suspeitos e executar resposta ativa contra eventos de segurança.
