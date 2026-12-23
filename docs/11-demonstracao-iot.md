# Exposição e impacto de dispositivos IoT

Uma câmera pode disponibilizar uma interface administrativa com configurações frágeis, permitir o acesso indevido a dados ou sofrer alterações de conteúdo. O exercício considera o impacto na confidencialidade e integridade e explica como reduzir esses riscos.

## Etapa 1: reconhecimento e impacto

[Shodan](https://help.shodan.io/the-basics/what-is-shodan) indexa metadados de serviços expostos na internet. Um resultado de busca permite identificar uma superfície de ataque, mas não comprova uma vulnerabilidade. Use o [inventário de exemplo](../demo/iot-camera/exposure-fixture.json) para interpretar IP, serviço anunciado e contexto de exposição sem consultar ativos de terceiros.

| Fase | O que observar | Impacto |
|---|---|---|
| Inventário | Serviço publicado, interface e versão quando disponíveis | Identificação da superfície de ataque |
| Avaliação | Credencial padrão, atualização e restrições administrativas | Aumento da probabilidade de acesso indevido |
| Exfiltração simulada | Arquivo de eventos copiado para outra pasta | Perda da confidencialidade |
| Defacement | Alteração do HTML do painel de teste | Perda da integridade |
| Recuperação | Restauração do painel e comparação de arquivos | Retorno ao estado conhecido |

### Experimento local

```bash
python3 scripts/demo/reconstruct-camera.py --output ./local-demo
```

Abra `local-demo/comparison.html` no navegador. Compare os estados iniciais e alterados. O programa gera seus próprios dados e arquivos; não efetua login, conexão de rede ou coleta de câmera real.

![Painel de teste](../demo/iot-camera/panel-comparison.png)

Resultado: três registros, 419 bytes copiados. SHA-256 gera uma impressão digital de 256 bits do conteúdo do arquivo. Se os hashes de dois arquivos coincidirem, a comparação indica que o conteúdo foi preservado; se forem diferentes, o conteúdo mudou. Na prática, uma verificação de integridade exige uma referência confiável.

## Etapa 2: hardening e detecção

Aplique o [checklist NISTIR 8259A](16-hardening-iot.md) ao dispositivo próprio conforme os recursos suportados. Na rede virtual, verifique serviços necessários, colete logs, emule falhas de autenticação e correlacione os eventos. Consulte [triagem](12-telemetria-e-triagem.md) e [resposta](05-active-response.md).

O painel local e o exercício de defesa são independentes. O painel representa os cenários apresentados na faculdade; não contém firmware real ou registros da câmera residencial.
