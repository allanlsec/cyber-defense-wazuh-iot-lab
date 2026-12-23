# 03 — Metodologia

1. Estabelecer escopo, autorização e inventário de ativos.
2. Contextualizar exposição IoT com metadados fictícios, sem buscar alvos de terceiros.
3. Demonstrar confidencialidade e integridade em réplica descartável do painel.
4. Aplicar hardening conforme fabricante: firmware, senha, serviços e rede. Registrar antes/depois sem segredos.
5. Preparar VMs isoladas, Wazuh Agent, OpenSSH e Nginx; verificar conectividade interna.
6. Registrar baseline; executar varredura e falhas SSH deliberadamente inválidas, limitadas.
7. Correlacionar eventos por origem, regra, janela e agente; separar rede, aplicação e autenticação.
8. Ensaiar detecção sem bloqueio; depois validar resposta temporária com allowlist.
9. Confirmar alerta, log de resposta, enforcement no firewall e acesso legítimo; testar expiração.
10. Registrar resultados e evidências sanitizadas. Não inferir números históricos não medidos.

[Cenários](04-cenarios-de-teste.md) · [Procedimento e rollback](13-reproducao.md) · [Testes](../tests/test-plan.md).
