# Checklist técnico de hardening para IoT

A [NISTIR 8259A](https://doi.org/10.6028/NIST.IR.8259A) descreve capacidades mínimas de segurança que dispositivos IoT devem oferecer. O checklist traduz essas capacidades em tarefas operacionais para dispositivos próprios. O procedimento exato para atualizar uma câmera depende do modelo e do fabricante.

| Capacidade NIST | Aplicação | Validação |
|---|---|---|
| Identificação do dispositivo | Inventariar modelo, versão e interfaces | Registro de ativo atualizado |
| Configuração do dispositivo | Limitar alterações a contas autorizadas; manter backup seguro | Teste de acesso e recuperação |
| Proteção de dados | Evitar exposição do vídeo e exportações; preferir transporte cifrado | Inspecionar configuração e fluxo autorizado |
| Acesso lógico às interfaces | Trocar credencial padrão, desativar interfaces desnecessárias, restringir administração à rede de gestão | Confirmar que credencial anterior não funciona e rever portas |
| Atualização de software | Conferir release oficial, integridade/autenticidade e compatibilidade; aplicar processo do fabricante | Verificar versão, funcionamento e opção de recuperação |
| Consciência de estado de segurança | Revisar eventos disponíveis e suportados; centralizar registros quando possível | Gerar evento de teste autorizado e confirmar registro |

## Sequência prática
1. Registre a configuração inicial e obtenha backup conforme o manual.
2. Faça manutenção em janela própria; preserve alimentação e acesso administrativo autorizado.
3. Atualize firmware quando suportado, com arquivo e procedimento oficiais. Não faça downgrade não aprovado.
4. Troque senhas de fábrica, elimine usuários desnecessários e revogue sessões antigas quando suportado.
5. Desative abertura automática de portas e acesso administrativo pela internet quando não necessário. Separe a VLAN ou rede de dispositivos da rede de gestão.
6. Valide os serviços essenciais, logs disponíveis e acesso pelo segmento autorizado.
7. Documente o estado final. Se o dispositivo não oferecer uma capacidade, registre a lacuna e aplique controle compensatório na rede.

**Importante:** a atualização real de firmware requer dispositivo físico e acesso autorizado. Este repositório apresenta o procedimento; o painel de demonstração não contém firmware. Para monitoramento do servidor Linux consulte [arquitetura](02-arquitetura.md).
