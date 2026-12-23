# Cenários de teste

| ID | Escopo | Estímulo | Sinal ou critério esperado |
|---|---|---|---|
| IOT-01 | Inventário | Análise de serviços no exemplo Shodan | Identificar superfície de exposição |
| IOT-02 | Confidencialidade | Cópia dos dados do painel | Preservação dos registros copiados |
| IOT-03 | Integridade | Defacement do painel local | Alteração observável e restauração validada |
| IOT-04 | Hardening | Checklist de configuração e atualização | Controle verificado ou lacuna registrada |
| NET-01 | Rede | Nmap das portas do servidor | Serviços acessíveis conforme configuração |
| SSH-01 | Autenticação | Tentativas deliberadamente inválidas | Log SSH com origem identificada |
| DET-01 | Correlação | Repetição da mesma origem | Regra 100032 após validação do logtest |
| NEG-01 | Falso positivo | Origens distintas ou fora da janela | Nenhum bloqueio indevido |
| AR-01 | Resposta | Regra correlacionada | Bloqueio observado no host |
| F2B-01 | Defesa independente | Ensaiar jail SSH | Ban e unban temporários |
| REC-01 | Recuperação | Expiração da política | Acesso restabelecido |
| NOT-01 | Notificação | Canal autorizado | Alerta recebido e rastreável |

Acesse [plano de teste](../tests/test-plan.md), [resultados](08-resultados-e-evidencias.md) e [evidências](../evidence/README.md).
