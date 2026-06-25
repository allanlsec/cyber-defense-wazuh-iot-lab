# Alertas por e-mail — notas

## Status

O envio de e-mail em tempo real foi validado durante os testes.

## Objetivo

Registrar e notificar eventos relevantes detectados pelo Wazuh, facilitando acompanhamento do incidente.

## Cuidados para publicação

Não publicar:

- endereço de e-mail real;
- credenciais SMTP;
- tokens;
- prints contendo remetente/destinatário real;
- cabeçalhos completos de e-mail;
- logs brutos com dados pessoais.

## Evidência futura

Adicionar print sanitizado do e-mail recebido, ocultando remetente, destinatário, IP real, hostname e horários exatos se necessário.
