# 06 — Regras Wazuh

## Arquivo de regras

As regras sanitizadas estão documentadas em:

```text
wazuh/local_rules.example.xml
```

## Regras incluídas

| ID | Objetivo |
|---:|---|
| 100010 | Base para correlação de conexão rejeitada/negada/SYN |
| 100011 | Detecção de possível varredura furtiva |
| 100021 | Nmap detectado via erro web |
| 100022 | Nmap detectado por múltiplos erros web |
| 100031 | Brute force crítico baseado em falha de autenticação |
| 100032 | Brute force múltiplo crítico |

## Cuidados

As regras foram publicadas como exemplo sanitizado. Antes de aplicar em outro ambiente, é necessário revisar:

- IDs disponíveis;
- severidade;
- grupos;
- regras base;
- compatibilidade com a versão do Wazuh;
- escopo de monitoramento;
- risco de falso positivo.

## Observação

O objetivo das regras é demonstrar customização e correlação em laboratório, não fornecer uma configuração universal pronta para produção.
