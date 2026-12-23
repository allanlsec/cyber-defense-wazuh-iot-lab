# Resultados, evidências e critérios de aceitação

## Demonstrações reproduzíveis

| Teste | Resultado | Artefato |
|---|---|---|
| Cópia local de dados | 3 registros, 419 bytes | [Métricas JSON](../demo/iot-camera/metrics.json) |
| Mudança de integridade | SHA-256 do painel mudou | [Painel alterado](../demo/iot-camera/defaced.html) |
| Restauração | SHA-256 igual ao estado inicial | [Painel restaurado](../demo/iot-camera/active-panel.html) |
| Política de detecção e resposta | 7 de 7 verificações passaram | [Relatório do modelo](../demo/response-policy/results.json) |

A política simulada comprova a lógica de decisão em entradas controladas, não a execução do Wazuh nem a latência de um firewall. Para implementar a política, utilize o [plano de ensaio](../tests/test-plan.md).

## Resultados do projeto acadêmico

As fontes do TCC apresentam a infraestrutura de três VMs, regras de exemplo, relato de detecção e mitigação e captura de evento SSH inválido no Wazuh. O valor 306 na captura corresponde aos resultados do filtro do dashboard, sem indicar o número de ataques ou bloqueios. Os registros originais de firewall, e-mail, câmera e firmware não estavam no backup.

## Medição em VMs

| Indicador | Cálculo ou verificação |
|---|---|
| MTTD | Horário do alerta menos horário do evento |
| MTTC | Horário do bloqueio confirmado menos horário do evento |
| Taxa de detecção | Ensaios detectados / ensaios válidos |
| Falsos positivos | Alertas em ensaios benignos / ensaios benignos |
| Recuperação | Remoção do bloqueio e retorno de acesso |

Essas métricas devem ser coletadas com relógios sincronizados e diferentes controles positivos/negativos. [Registro de testes](../tests/test-record.template.csv), [investigação SOC](15-investigacao-e-validacao.md) e [inventário](../evidence/README.md).
