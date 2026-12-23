# Validação da edição pública

## Verificações efetuadas antes de empacotar

- Todos os caminhos de arquivos do ZIP original foram mantidos. Documentação reestruturada, sem perda do XML de regras de exemplo: o arquivo histórico permaneceu byte a byte igual.
- Captura VirtualBox com padronização visual dos nomes e do status das VMs. Captura de SSH do artigo revisada visualmente; valores de host, usuário, IP, ID e timestamp ocultados com retângulos opacos. A contagem do gráfico não foi reinterpretada como número de ataques.
- Apresentação de 20 páginas e arquitetura de 6 páginas conferidas por renderização e inspeção visual de todas as páginas, extração de texto, limites dos elementos e propriedades PDF; sem metadados customizados ou stream de metadados identificado. Ambos refletem a distinção entre histórico, reconstrução e validações pendentes.
- Imagens PNG regravadas sem chunks textuais comuns, EXIF ou XMP.
- Links Markdown internos, sintaxe Bash, XML bem-formado, JSON/JSONL e compilação Python verificados offline.
- Reconstrução da câmera executada em pasta nova e repetida em destino temporário; hashes de todos os artefatos do script coincidiram e proteção contra sobrescrita passou. Cópia sintética: três registros, 419 bytes. Hash do painel alterado diferente e restauração idêntica.
- Varredura textual por identificadores históricos conhecidos e nomes acadêmicos de terceiros: nenhum achado na cópia pública. Identificadores de exemplo e nome autorizado do responsável foram mantidos.

- Simulação de política executada: sete verificações aprovadas, relatório determinístico e proteção contra sobrescrita.

## Limites

A validação estática não comprova semântica de regras Wazuh, eficácia de firewall ou compatibilidade de versões. Nmap, Hydra, Active Response, Fail2Ban e atualização de firmware não foram executados nas VMs nesta revisão; testes ao vivo permanecem pendentes. Não há garantia absoluta de ausência de todos os metadados ou indicadores de proveniência. As URLs técnicas apontam a fontes oficiais; nem todos os links externos foram testados individualmente nesta revisão. Nenhum commit, push ou alteração no GitHub foi executado.

Verificação local repetível:

    python3 scripts/validation/check-repository.py

Consulte [plano de testes](../tests/test-plan.md), [inventário de evidências](../evidence/README.md) e [publicação](../docs/guia-publicacao-github.md).
