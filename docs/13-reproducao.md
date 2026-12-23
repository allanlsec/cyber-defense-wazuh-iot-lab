# 13 — Runbook: reprodução, validação e rollback

Procedimento de implantação e testes em laboratório. Confirme a compatibilidade dos pacotes Wazuh e dos serviços antes de aplicar os fragmentos.

## A — Preparação
1. Snapshots das três VMs e console VirtualBox disponível. Instale/atualize pacotes oficiais em fase de manutenção separada; desconecte uplink para testes.
2. Configure Internal Network dedicada com endereços de [arquitetura](02-arquitetura.md), sem rota padrão. Verifique ip -br addr e ip route nas VMs. Não reutilize LAN.
3. Instale Wazuh pela [documentação oficial](https://documentation.wazuh.com/), agente compatível no IOT-LAB; valide status e envio de evento.
4. Configure Nginx/OpenSSH via pacotes da distro. Não habilite login de root nem enfraqueça produção. Se senha SSH estiver desativada, use fixtures de log em vez de reduzir segurança de host real.

## B — Backup
No Manager 4.x, se os arquivos existirem:

    sudo cp -an /var/ossec/etc/ossec.conf /var/ossec/etc/ossec.conf.before-iot-lab
    sudo cp -an /var/ossec/etc/rules/local_rules.xml /var/ossec/etc/rules/local_rules.xml.before-iot-lab

No agente faça backup separado de /var/ossec/etc/ossec.conf. Use sufixo novo caso backup anterior exista; confira integridade. Copie configurações de Nginx e Fail2Ban de acordo com instalação. Não publicar backups.

## C — Coleta e regras, sem bloqueio
Revise [localfiles](../configs/wazuh/agent/localfile.example.xml), [regras](../configs/wazuh/manager/local_rules.reviewed.xml) e [Nginx](../configs/nginx/lab-site.conf.example). Mescle os fragmentos na instalação; não carregue IDs duplicados. Ubuntu pode usar journal em vez de auth.log; não colete a mesma fonte duas vezes. No manager use sudo /var/ossec/bin/wazuh-logtest e teste repetição de eventos na mesma sessão. No agente use sudo /var/ossec/bin/wazuh-logcollector -t se a versão oferecer opção; sudo nginx -t valida Nginx. Depois de aprovar mudanças reinicie apenas o serviço alterado (sudo systemctl restart wazuh-manager ou sudo systemctl restart wazuh-agent em 4.x); valide status e logs.

## D — Testes autorizados
Na raiz do projeto, dentro do KALI-LAB e com a rede isolada:

    bash scripts/reconnaissance/nmap-lab.sh
    bash scripts/attack-simulation/hydra-ssh-lab.sh

Confirme origem e rota direta. Mantenha saída privada. [Plano de teste](../tests/test-plan.md). Não execute Hydra contra serviço que não seja seu IOT-LAB; não procure credencial válida. As fixtures simulam eventos sem depender de serviço real.

## E — Contenção
Após validar regra 100032 e srcip, revise [Active Response](../configs/wazuh/manager/active-response.example.xml) e allowlist. Verifique comando existente e backend; teste observação primeiro e Wazuh/Fail2Ban em rodadas separadas. Na jail, confira sudo fail2ban-client -t antes de aplicar.

**Bloqueio manual opcional** no IOT-LAB descartável com iptables e console, somente se a regra não existir previamente:

    sudo iptables -I INPUT 1 -s 192.168.77.10 -m comment --comment IOT_LAB_TEST -j DROP
    sudo iptables -C INPUT -s 192.168.77.10 -m comment --comment IOT_LAB_TEST -j DROP
    sudo iptables -D INPUT -s 192.168.77.10 -m comment --comment IOT_LAB_TEST -j DROP

Último comando reverte exatamente a regra criada. Não persista, não use flush, não bloqueie IP de gestão. Se backend incompatível, não executar. Conferir ação efetiva e acesso de controle.

## F — Rollback
Desabilite a resposta adicionada, restaure os backups aprovados, revalide e reinicie apenas o serviço afetado. Para Fail2Ban, remova a jail dedicada/restaure backup, unban somente IP de laboratório (sudo fail2ban-client set sshd unbanip 192.168.77.10). Wazuh usa suas próprias regras; aguarde timeout e confirme remoção. Remova apenas o bloqueio manual exato se presente. Se falhar, use console/snapshot. Preserve logs privadamente.

## G — Demo de câmera
Execute a [reconstrução offline](../demo/iot-camera/README.md) em pasta nova. Sem acesso a Shodan, câmera, internet ou firmware real.

## H — Validação da política

Execute `python3 scripts/demo/simulate-response-policy.py --output ./policy-run` para verificar os sete casos de decisão. Consulte a [investigação SOC](15-investigacao-e-validacao.md) para confirmar decisão e recuperação em VMs.

## I — Interpretação dos testes de rede e autenticação

Antes da execução dos scripts, compare os serviços esperados com a escuta efetiva no IOT-LAB:

```bash
ip -br addr
sudo ss -ltnp
sudo sshd -T | grep -E '^(passwordauthentication|permitrootlogin|maxauthtries) '
sudo nginx -t
```

Portas abertas no Nmap mostram serviços alcançáveis; portas fechadas indicam ausência de escuta ou rejeição; filtradas indicam que o estado não pôde ser determinado por causa do filtro. A interpretação exige a configuração do serviço, registros e controles de firewall. A saída do Hydra, por sua vez, não é evidência de bloqueio: as tentativas deliberadamente inválidas fornecem estímulos para estudar falhas de autenticação. Observe os registros do IOT-LAB e correlacione com o WAZUH-LAB.

Compare o resultado antes e depois da mitigação por meio de um teste de acesso autorizado, da regra de firewall e dos logs. Não conclua que houve proteção apenas porque uma conexão falhou. Preserve a autenticação forte e use fixtures quando a senha estiver desabilitada. A [investigação SOC](15-investigacao-e-validacao.md) descreve a confirmação por evidência.
