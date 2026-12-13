# ZAI-016 — Gravação MIDI: contadores, diagnóstico e revisão acessível

**Data:** 13/12/2026. **Relato do mantenedor:** no APK principal 0.9.76, a gravação aparenta começar (cronômetro avança), mas não é possível salvar a composição nem exportar a tomada .mid. O Piano Livre já gravava antes. **Diagnóstico físico ainda pendente**: o relato não informa a contagem de eventos recebidos ou se os botões aparecem desabilitados ou são inacessíveis. Não afirmar causa definitiva.

## Auditoria do código e versão

- Último APK público em `zai/downloads`: 0.9.76-open-beta/code85, assinatura permanente.
- Comparação das árvores do APK 0.9.75/0.9.76: `MainActivity.java`, `MidiTakeRecorder.java`, `CreationJournal.java`, `MidiConnection.java` e `AndroidMidiPorts.java` idênticos. Mudanças recentes em `MusicCreationScreen.java` (aba Aprender) e `PianoScreens.java` (navegação).
- Fluxo real: `Gravar` inicia `MidiTakeRecorder` com relógio monotônico; `MainActivity.createReceiver` decodifica MIDI e encaminha a `captureCreationMidi`; `Parar` muda para `REVIEW`; `Salvar composição` e `Exportar tomada MIDI` só habilitam em `REVIEW` com `eventCount()>0`. **O cronômetro sozinho não garante recepção MIDI**.
- No layout ZAI-010, comandos de salvar/exportar estão no painel contextual à direita, que rola verticalmente. O botão `Revisar gravação` no painel esquerdo conduz à revisão mas não informa o número de eventos. Mensagens de erro de salvamento já preservam diário e dados.

## Objetivo aprovado por necessidade de reparo

Sem alterar motor MIDI, port protocol, arquivos `.plc/.pls/.mid`, identidades, assinatura, perfis nem dados:
1. Exibir um diagnóstico objetivo **durante a gravação**: mensagens recebidas pela Activity desde o início, eventos efetivamente registrados e número de notas registradas.
2. Diferenciar **porta MIDI sem eventos** de **mensagens recebidas mas não persistidas**. A origem desses contadores precisa estar clara; o contador `receivedMessages` inclui mensagens de outros comandos e o contador da gravação reflete `MidiTakeRecorder.eventCount`.
3. Ao pressionar `Parar` sem eventos, manter sessão recuperável e oferecer explicação com ação direta para o diagnóstico USB-MIDI, sem permitir exportação vazia nem descartar silenciosamente. O botão Descartar continua exigindo confirmação.
4. Após parar **com dados**, abrir a revisão e posicioná-la no início para que `Salvar composição` e `Exportar tomada MIDI` fiquem acessíveis; tornar claro o fluxo `Gravar → Parar → Revisar → Salvar/Exportar` e não exigir internet.
5. Fortalecer testes Android com captura MIDI por `MainActivity.createReceiver` (não só `onMidiMessage` direto), verificação de controles após parar e exportação .mid via SAF. Não interpretar testes sintéticos/emulador como validação do Yamaha P-45.
6. Caso a falha real seja ausência de mensagens no piano do usuário, o resultado exige diagnóstico físico do dispositivo, cabos e porta selecionada. A atualização corrige a experiência e melhora a observabilidade, mas não prova sanar problema de hardware ou sistema sem o contador físico.

## Testes e entrega

- Contratos estáticos das mensagens e segurança da gravação; JVM `MidiTakeRecorderTest` e `MidiStandardFileWriterTest`; build Android debug.
- Smoke GUI Android do novo aviso de zero eventos e o fluxo de sucesso com MIDI sintético, salvamento e exportação SAF (sem USB real).
- Pull request protegido para `zai/lab`, `main` não alterada.
- Se checks aprovados, criar APK principal 0.9.77-open-beta/code86 com os mesmos GitHub Actions Secrets e comparar SHA-256 dos mesmos bytes publicados em `zai/downloads`. Sem tocar em repositório histórico privado, Releases, tags ou permissões.
