# Scripts do laboratório

| Script | Função | Ambiente |
|---|---|---|
| [Nmap](reconnaissance/nmap-lab.sh) | Descoberta de três serviços TCP | KALI-LAB, rede interna |
| [Hydra](attack-simulation/hydra-ssh-lab.sh) | Geração de falhas SSH deliberadas e limitadas | KALI-LAB, rede interna |
| [Painel IoT](demo/reconstruct-camera.py) | Cópia de dados, alteração e restauração | Python 3 local |
| [Política de resposta](demo/simulate-response-policy.py) | Verificação da lógica de correlação e contenção | Python 3 local |
| [Validação](validation/check-repository.py) | Validação estática e ensaios reproduzíveis | Python 3 local |

Os exemplos de rede verificam a rota e requerem confirmação de escopo. Os scripts Python geram dados em diretório novo, sem rede. Para implantação e verificação no Wazuh, siga o [runbook](../docs/13-reproducao.md) e o [procedimento SOC](../docs/15-investigacao-e-validacao.md).
