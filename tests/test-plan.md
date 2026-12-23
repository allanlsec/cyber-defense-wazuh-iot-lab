# Plano de testes

Executar somente em ambiente isolado autorizado, com snapshots e relógios sincronizados. Registrar evidências sanitizadas.

| ID | Estímulo | Critério de aceitação | Reversão | Estado nesta edição |
|---|---|---|---|---|
| IOT-1 | demo offline, pasta nova | cópia sintética igual por hash | apagar apenas pasta demo | executado localmente |
| IOT-2 | painel antes/depois | hash muda; restauração igual | restaurar HTML | executado localmente |
| NET-1 | scan três portas | open/closed/filtered conforme serviço | nenhuma alteração | pendente em VM |
| SSH-1 | login inválido/fixture | decoder, base e srcip | sem bloqueio | fixture criada; logtest pendente |
| SSH-2 | repetição mesma origem | regra 100032 e origem correta | parar teste | pendente |
| NEG-1 | normal/duas origens | ausência de alerta crítico indevido | nenhuma | pendente |
| NEG-2 | sem srcip/IP confiável | não bloquear | allowlist | pendente |
| AR-1 | regra correlacionada + AR aprovado | ação, firewall, controle legítimo | timeout | pendente |
| F2B-1 | ensaio separado | jail, IP, expiração | unban específico | pendente |
| REC-1 | timeout | acesso retorna sem bloqueio residual | console/snapshot | pendente |
| NOT-1 | alerta e relay autorizado | e-mail recebido sem segredo | desativar canal | pendente |
| FW-1 | dispositivo próprio | firmware e credencial verificados | fabricante | pendente nesta edição |

[Registro de teste](test-record.template.csv). Não contabilizar falhas ou eventos não observáveis como sucesso.

## Critérios verificados em simulação
A [política de resposta](../demo/response-policy/README.md) testa a lógica de correlação, isolamento de origens, expiração, allowlist e ausência de IP. Os sete testes passaram no modelo local. Os ensaios Wazuh/Fail2Ban nas VMs exigem execução independente.
