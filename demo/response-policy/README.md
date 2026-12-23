# Simulação da política de resposta

O exercício modela a correlação por IP, a janela de observação e o ciclo de bloqueio e recuperação. Não depende de VMs, rede, gerenciador Wazuh ou firewall. A execução abaixo gera um novo arquivo JSON e verifica sete condições de segurança.

```bash
python3 scripts/demo/simulate-response-policy.py --output ./policy-run
```

## Cenários

| Entrada | Resposta esperada |
|---|---|
| Cinco falhas da mesma origem em 120 s | Emissão da decisão de bloqueio |
| Nova conexão durante os 300 s | Conexão bloqueada no modelo |
| Conexão administrativa durante o bloqueio | Acesso mantido |
| Nova tentativa após expiração | Acesso recuperado |
| Cinco falhas distribuídas entre duas origens | Nenhum bloqueio |
| Falhas fora da janela temporal | Nenhum bloqueio |
| Origem protegida ou ausente | Somente observação |

[Resultados JSON](results.json): sete verificações passaram de forma determinística. Os tempos são entradas de um relógio simulado, não medições de latência. Este programa não substitui o logtest do Wazuh nem valida regras efetivas do firewall. Para validar a implementação, siga o [plano de ensaios](../../tests/test-plan.md) e o [runbook](../../docs/13-reproducao.md).
