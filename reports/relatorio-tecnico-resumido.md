# Relatório técnico | IoT Detection & Response Lab

Allan Lopes da Silva, Defesa Cibernética, Faculdade Impacta, 2026.

## Problema
Câmeras e outros dispositivos IoT podem disponibilizar serviços vulneráveis a falhas de configuração e autenticação. O comprometimento pode afetar a privacidade, a integridade da interface e a disponibilidade.

## Metodologia
O projeto integra a descoberta de exposição e o impacto de um comprometimento simulado ao hardening e à resposta defensiva. A infraestrutura virtual utiliza Kali Linux, um servidor Ubuntu monitorado e um gerenciador Wazuh. As regras distinguem eventos de rede, aplicação e autenticação, com atenção especial a correlação e controle de falsos positivos.

## Resultado
Os artefatos do TCC mostram três VMs e um evento de autenticação inválida no Wazuh. A demonstração local de câmera verificou cópia e restauração por SHA-256. O modelo de resposta passou sete condições lógicas de detecção e contenção, incluindo recuperação de acesso e preservação da administração. A validação em VMs dos parâmetros revisados permanece um ensaio independente.

## Conclusão
O laboratório oferece base para estudar hardening, monitoramento SIEM/XDR, engenharia de detecção e resposta a incidentes. Sensores de rede, inventário de firmware/CVE, métricas de tempo e testes de falsos positivos são evoluções relevantes.

[Resultados detalhados](../docs/08-resultados-e-evidencias.md) | [Evidências](../evidence/README.md) | [Roadmap](../docs/10-proximos-passos.md)
