# 07 — Dificuldades técnicas e soluções

## 1. Configuração inicial das VMs e comunicação de rede

**O que aconteceu:**  
Durante a montagem inicial do laboratório, as VMs responsáveis pelo Wazuh Manager e pelo servidor Nginx/Wazuh Agent não conseguiam se comunicar corretamente. Isso impedia a validação básica do ambiente, como testes de conectividade, envio de logs e integração entre agente e manager.

**Causa provável:**  
As máquinas estavam em configurações de rede diferentes ou com endereçamento incompatível dentro do VirtualBox, o que impedia que os componentes do laboratório estivessem na mesma faixa de comunicação.

**Como investiguei:**  
Foram revisadas as configurações de rede no VirtualBox, o modo de conexão das placas virtuais, os endereços IP atribuídos às VMs e os testes básicos de conectividade entre os hosts.

**Como resolvi:**  
As VMs foram reorganizadas na mesma rede e faixa de IP, permitindo comunicação entre o Wazuh Manager, o servidor monitorado e a máquina de testes.

**Resultado:**  
Após o ajuste, as VMs passaram a se comunicar corretamente, possibilitando testes como `ping`, conexão entre agente e manager, envio de logs e continuidade da implementação do laboratório.

## 2. Criação e ajuste de regras customizadas no Wazuh

**O que aconteceu:**  
Houve dificuldade inicial para criar, ajustar e validar regras customizadas no Wazuh, especialmente para diferenciar eventos comuns de eventos que deveriam gerar alertas de maior severidade, como brute force e varredura de portas.

**Causa provável:**  
A dificuldade estava relacionada à estrutura dos arquivos de configuração, possíveis erros de sintaxe, identação, uso de IDs de regras, sobrescrita de regras existentes e necessidade de correlação correta entre eventos.

**Como investiguei:**  
A investigação foi feita por meio da documentação oficial do Wazuh, análise dos logs gerados, revisão dos arquivos de regras e apoio do ChatGPT e Gemini como ferramentas auxiliares para interpretação dos erros e organização dos testes.

**Como resolvi:**  
As regras foram ajustadas em formato adequado, evitando duplicidade, falhas de edição e conflitos com regras já existentes. Também foram realizados testes sucessivos para verificar se os eventos geravam alertas no nível esperado.

**Resultado:**  
As regras customizadas passaram a funcionar conforme esperado, permitindo identificar eventos de brute force, tentativas suspeitas de autenticação e indícios de varredura de rede.

## 3. Active Response não bloqueando corretamente no primeiro momento

**O que aconteceu:**  
Mesmo com os alertas sendo gerados pelo Wazuh, a resposta automática não bloqueou o IP atacante corretamente nas primeiras tentativas. Isso dificultou a validação do ciclo completo de ataque, detecção e contenção.

**Causa provável:**  
A causa estava relacionada à configuração do Active Response, associação correta entre regra, nível de severidade e comando de bloqueio, além da necessidade de validar se o mecanismo de firewall-drop/fail2ban estava sendo acionado no host monitorado.

**Como investiguei:**  
Foram analisados os alertas gerados pelo Wazuh, os logs do agente, os registros de resposta ativa e o comportamento do firewall após a execução dos testes. Também foram realizados testes manuais de bloqueio para diferenciar falha de detecção de falha na resposta.

**Como resolvi:**  
A configuração foi revisada até que as regras críticas acionassem corretamente a resposta ativa. O processo envolveu ajustes no relacionamento entre alerta, regra customizada, severidade e mecanismo de bloqueio, além de validação prática com novas tentativas de acesso.

**Resultado:**  
O Active Response passou a funcionar corretamente, bloqueando o IP de origem do ataque. A validação foi feita observando o bloqueio no firewall, a falha de novo acesso SSH pelo atacante e a geração de alerta no Wazuh.

## 4. Validação da detecção correta dos ataques

**O que aconteceu:**  
Durante os testes, foi necessário confirmar se os eventos gerados realmente representavam os ataques simulados e se o Wazuh estava classificando corretamente cada situação, sem confundir eventos normais com atividade maliciosa.

**Causa provável:**  
A dificuldade ocorreu porque eventos de autenticação, varredura e erros de serviço podem gerar logs semelhantes em alguns cenários. Por isso, era necessário correlacionar horário, IP de origem, serviço afetado, regra acionada e severidade do alerta.

**Como investiguei:**  
Foram comparados os testes executados na máquina Kali com os eventos exibidos no Wazuh, os registros em `/var/log/auth.log`, os logs do sistema, os alertas gerados e o comportamento do bloqueio após a tentativa de ataque.

**Como resolvi:**  
A validação foi feita de forma incremental: primeiro confirmando a comunicação entre as VMs, depois gerando eventos simples, em seguida testando força bruta e varredura, e por fim verificando se o alerta, o bloqueio e o e-mail eram acionados corretamente.

**Resultado:**  
Foi possível validar o fluxo completo do laboratório: geração do evento suspeito, coleta do log pelo agente, correlação pelo Wazuh Manager, alerta de segurança, envio de e-mail em tempo real e bloqueio do IP atacante.
