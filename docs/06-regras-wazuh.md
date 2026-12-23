# 06 — Engenharia de detecção

[XML histórico](../wazuh/local_rules.example.xml) mantém os seis IDs do original. [XML revisado](../configs/wazuh/manager/local_rules.reviewed.xml) é candidato para teste em Wazuh 4.x; não carregar ambos simultaneamente.

| ID | Original | Revisão / avaliação |
|---|---|---|
| 100010 | nível 3; base 500; regex rejeição/SYN | requer decoder e logs de firewall; texto sozinho não prova scan |
| 100011 | nível 12; frequência 3; janela 2400s; mesma origem | alerta possível padrão; sem bloqueio automático inicial |
| 100021 | nível 14; base 31101; overwrite | erro web isolado, nível moderado; não prova Nmap |
| 100022 | nível 14; base 31151; overwrite | múltiplos erros web → investigação |
| 100031 | nível 15; base 5710; overwrite | falha/usuário inválido individual → alerta base moderado |
| 100032 | nível 15; base 5551; overwrite | candidato correlaciona 100031 por IP (5/120s propostos) |

O atributo overwrite não é necessário para IDs novos e foi removido no candidato. Confira IDs base 500, 31101, 31151, 5710 e 5551 na versão instalada, assim como campos decodificados. Não presuma que presença de texto significa origem extraída. Frequência observada pode variar por versão e sessão.

No Manager 4.x e com snapshot:

    sudo /var/ossec/bin/wazuh-logtest

Cole [logs sintéticos SSH](../evidence/synthetic/ssh-invalid.log) na mesma sessão para examinar correlação. Teste evento benigno, origens distintas e ausência de srcip. Observe descrição, ID, nível, grupos, origem. Logtest não bloqueia de fato.

[Ruleset XML](https://documentation.wazuh.com/current/user-manual/ruleset/ruleset-xml-syntax/index.html) · [Logtest — fonte oficial](https://github.com/wazuh/wazuh-documentation/blob/main/source/user-manual/ruleset/testing.rst) · [Detecção de brute force](https://documentation.wazuh.com/current/proof-of-concept-guide/detect-brute-force-attack.html).

## Extensão didática — eventos do painel offline

O demo gera quatro [eventos JSONL](../demo/iot-camera/iot-demo-events.jsonl) classificados como sintéticos. As [regras 100100–100104](../configs/wazuh/manager/iot-demo-rules.example.xml) são NOVAS, separadas do conjunto histórico, para ensaio do decoder JSON no logtest. Confira conflitos de ID e resultado de decodificação; não importar em produção. Não ligar essas regras a firewall-drop: não apresentam srcip confiável nem tráfego real. Execução Wazuh ao vivo pendente.
