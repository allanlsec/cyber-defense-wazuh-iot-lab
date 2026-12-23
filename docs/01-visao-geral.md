# 01 — Visão geral e objetivos

Dispositivos IoT podem manter credenciais de fábrica, firmware desatualizado, serviços desnecessários e interfaces administrativas expostas. O comprometimento pode afetar confidencialidade, integridade e disponibilidade. A proposta combina hardening, telemetria, detecção e contenção. Referência: [NISTIR 8259A](https://doi.org/10.6028/NIST.IR.8259A).

## Objetivos
- Construir uma PoC de smart house em laboratório com três papéis virtuais e detecção baseada em host.
- Demonstrar os riscos de descoberta de ativos, acesso indevido, retirada de dados e deface em escopo autorizado.
- Contextualizar atualização de firmware, troca de senha e segmentação.
- Reproduzir falhas SSH e varreduras limitadas; correlacionar logs no Wazuh e conter a origem.
- Documentar dificuldades, resultados qualitativos e limites da evidência.

O artigo e os slides sustentam o laboratório de defesa. A etapa de câmera e o hardening apresentado aos professores foram detalhados posteriormente pelo autor; não há prints ou registros históricos dessa câmera, transferência, firmware ou configuração de senha. A réplica usa somente dados sintéticos. Não há evidência de Wazuh Agent instalado na câmera.

Fora do escopo: acesso a terceiros, exploração de câmeras desconhecidas, backdoor, DoS, scanner CVE, n8n/IA em execução e validação de produção. [Roadmap](10-proximos-passos.md).
