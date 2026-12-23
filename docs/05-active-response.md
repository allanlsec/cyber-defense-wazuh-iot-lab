# 05 — Active Response e contenção

O relato histórico descreve alerta, bloqueio firewall-drop, Fail2Ban como apoio, notificação e falha de acesso posterior. Não há captura de alerta correlacionado ou regra de firewall no ZIP.

[Fragmento clássico Wazuh 4.x](../configs/wazuh/manager/active-response.example.xml): regra 100032, localização local (agente que gerou evento), timeout 300 s proposto. Valide srcip e allowlist; não aplicar bloqueio a qualquer alerta por nível. Verifique a versão: [exemplo clássico firewall-drop](https://wazuh.com/blog/responding-to-network-attacks-with-suricata-and-wazuh-xdr/) · [Active Response](https://documentation.wazuh.com/current/user-manual/capabilities/active-response/index.html).

1. Preserve os arquivos de configuração e acesso ao console.
2. Exclua loopback, manager e endereços administrativos do bloqueio.
3. Observe e valide regras no logtest; inspecione srcip e falsos positivos.
4. Mescle apenas o fragmento; se o comando existir, não duplique. Confirme backend de firewall.
5. Correlacione alerta, log de execução, regra efetiva e falha temporária de acesso; confira acesso de controle.
6. Aguarde timeout e confira remoção. Wazuh e Fail2Ban podem sobrepor bloqueios; ensaie uma camada por vez.

[Fail2Ban jail](../configs/fail2ban/sshd.local.example) propõe cinco falhas em 120s, ban de 300s. Parâmetros não recuperados. [Fail2Ban upstream](https://github.com/fail2ban/fail2ban/blob/master/config/jail.conf).
No IOT-LAB, verifique:

    sudo fail2ban-client -t
    sudo fail2ban-client status sshd
    sudo iptables -S
    sudo tail -n 40 /var/ossec/logs/active-responses.log

Se backend nftables, use sudo nft list ruleset. Caminhos e comandos dependem da versão. Reversão do ban pela jail: sudo fail2ban-client set sshd unbanip 192.168.77.10. Nunca limpe todo o firewall. [Runbook completo](13-reproducao.md).
