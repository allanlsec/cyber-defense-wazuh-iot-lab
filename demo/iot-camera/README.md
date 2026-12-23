# Offline camera impact demonstration

**Proveniência:** reconstrução didática executada nesta edição com dados totalmente fictícios. Não é captura real da câmera, pesquisa Shodan nem comprovação da apresentação histórica.

## Executar

Na raiz do repositório com Python 3:

    python3 scripts/demo/reconstruct-camera.py --output ./local-demo

O destino precisa ser inexistente. Não são usados pacotes externos, sockets, credenciais, vídeo real ou internet. Abra comparison.html, baseline.html ou defaced.html em navegador local (os arquivos contêm CSS inline apenas).

## Artefatos publicados

- [Banner fictício](exposure-fixture.json), inspirado no conceito de inventário de serviços [Shodan](https://help.shodan.io/the-basics/what-is-shodan).
- [Dados sintéticos](synthetic-data.json) e [cópia local](exported-data.json).
- [Estado original](baseline.html), [estado alterado](defaced.html) e [estado restaurado](active-panel.html).
- [Comparação HTML](comparison.html) e [PNG](panel-comparison.png).
- [Métricas verificadas](metrics.json): bytes e número de registros sintéticos, SHA-256, verificação da cópia e da restauração.

O script não executa exfiltração remota e não testa falha de autenticação. A saída demonstra analogia de perda de confidencialidade/integridade. Para hardening e resposta ativa, consulte [etapa 2](../../docs/11-demonstracao-iot.md).

## Engenharia de detecção opcional

[Eventos JSONL sintéticos](iot-demo-events.jsonl) registram exposição conceitual, cópia, alteração e restauração. Os eventos foram produzidos pelo script local; não foram detectados por Wazuh nesta edição. [Regras didáticas candidatas](../../configs/wazuh/manager/iot-demo-rules.example.xml) classificarão registros de exemplo após teste do decoder JSON; [localfile opcional](../../configs/wazuh/agent/iot-demo-localfile.example.xml) descreve coleta. Não vincular estas regras a Active Response: não existe origem de rede confiável no JSONL.

A comparação PNG é uma ilustração vetorial renderizada a partir de [fonte SVG](panel-comparison.svg), utilizando os estados e métricas calculados; não é captura de navegador nem de painel verdadeiro.
