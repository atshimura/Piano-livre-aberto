# ZAI-016 — Entrega: diagnóstico de gravação MIDI e APK principal 0.9.77

**Data:** 13/12/2026. **Situação:** código integrado em `zai/lab`, APK principal assinado 0.9.77/code86 gerado e publicado em `zai/downloads`. Não modifica `main`, repositório histórico privado, Release/tag ou Play Store. **Falha relatada pelo usuário no dispositivo real ainda não pode ser declarada corrigida sem teste físico.**

## Relato e diagnóstico

Na 0.9.76, o usuário observou o cronômetro de gravação avançar, mas não conseguiu salvar a composição nem exportar MIDI. A auditoria comparou 0.9.75 e 0.9.76: `MainActivity.java`, `MidiTakeRecorder.java`, `CreationJournal.java`, `MidiConnection.java` e `AndroidMidiPorts.java` permaneceram binariamente idênticos; mudaram a integração do Aprender à navegação e componentes da UI. O código do botão `Gravar` inicia uma tomada e seu relógio independentemente de notas recebidas. Após `Parar`, **Salvar/Exportar são propositalmente habilitados apenas quando `eventCount()>0`**, para impedir arquivos MIDI vazios. A versão anterior não explicava isso de forma clara. Não temos evidência de que a origem física da falha seja cabo, porta, bloqueio de mensagem ou interface.

## Mudanças funcionais

- Ao iniciar a gravação, é registrado o total de mensagens MIDI que a Activity havia recebido. Durante a tomada o cartão exibe **“Recebidos pelo app: N · Gravados: M”**, além de notas e eventos. A diferença permite distinguir problema na recepção da Activity e problema no encaminhamento ao gravador. Mensagens recebidas são de vários tipos de canal; não representam necessariamente notas.
- Ao tocar **Parar** com **zero eventos MIDI**, surge explicação contextual: se o aplicativo não recebeu nenhuma mensagem ou se recebeu mensagens mas não conseguiu gravar os eventos. O diálogo oferece **Diagnóstico USB-MIDI** e **Voltar à revisão**, não apaga dados e não permite exportação sem eventos. A pessoa pode observar dispositivo, porta de entrada, contador acumulado e última mensagem. Descartar continua exigindo confirmação específica.
- Se existem eventos válidos, **Salvar composição** e **Exportar tomada MIDI** permanecem habilitados na revisão. A rolagem do painel da direita é reposicionada ao topo para mostrar esses controles, sem sobrepor o painel esquerdo.
- Sem mudanças nas estruturas `.plc`, `.pls`, `.mid`, journal, descodificador, motor MIDI, sem bibliotecas, INTERNET, telemetria ou permissões adicionais; backup e perfis preservados.

## Evidências efetivamente verificadas

- **Código PR #161:** integrado em `zai/lab` (merge `41c2d48d244f7903dce8b728e0ed7fe116ed2795`) após **20/20 checks verdes**. Contrato de diagnóstico com **40 verificações aprovadas**.
- **Teste Android dirigido [#49107530341](https://github.com/atshimura/Piano-livre-aberto/actions/runs/49107530341): SUCCESS.** Emulador Android 10, pacote debug temporário em sandbox sem dados do usuário: (1) tomada vazia apresenta diagnóstico, (2) receptor `MainActivity.createReceiver` processa notas MIDI sintéticas, (3) revisão habilita Salvar/Exportar, (4) composição é salva, (5) app reinicia, (6) `ACTION_CREATE_DOCUMENT` exporta MIDI e arquivo é lido de volta com **quatro notas**. Marcador `ZAI016_RECORDING_SAVING_EXPORT_PASS empty=true midiReceiver=true save=true SAF=true notes=4`.
- **Regressões:** os workflows pré-integração de outras telas passaram. O teste de fluxo amplo legado `emulator_creation_functional.py` chegou a salvar uma composição mas depois encontrou falha numa etapa de navegação para Lixeira, sem relação comprovada com a gravação; o caso dirigido substituiu esse roteiro para verificar os caminhos afetados, sem declarar aquele roteiro amplo aprovado. No PR de assinatura, dois checks inicialmente falharam com HTTP 429 da fonte Maven (dependências, não código); foram repetidos e finalizaram verdes.
- **APK PR #162:** workflow principal de atualização integrado em `zai/lab` (merge `fecbef4b87cd9ec674de410b6c87d725c07e065d`) após **19/19 verificações verdes**. [GitHub Actions #49107982199](https://github.com/atshimura/Piano-livre-aberto/actions/runs/49107982199) SUCCESS: APK release principal `br.org.pianolivre.opensource`, **0.9.77-open-beta/code86**, assinatura dos Secrets permanentes, sem permissão INTERNET nem aplicação debuggable, SHA-256 confirmado.
- **Downloads PR #163:** [GitHub Actions #49108947983](https://github.com/atshimura/Piano-livre-aberto/actions/runs/49108947983) SUCCESS: recuperou o **APK original assinado**, validou hash/assinatura/versão antes da cópia e comparou o hash dos bytes publicados em `zai/downloads` após push: `DOWNLOAD_GITHUB_PUBLICADO_SHA256_OK`. A distribuição não recompilou nem resignou.

## Download

- **APK 0.9.77 principal:** https://raw.githubusercontent.com/atshimura/Piano-livre-aberto/85fa9311888057264e706b5c4dd4e41c2e282247/apks/principal/PianoLivre-Principal-0.9.77-open-beta-assinado.apk
- **Metadados/assinatura/versão:** https://github.com/atshimura/Piano-livre-aberto/blob/zai/downloads/apks/principal/PianoLivre-Principal-0.9.77-open-beta-SHA256.txt
- **SHA-256 do arquivo (original e publicado):** `0e57cb777a2ed3cc246a7e57e04dbb61ade385bdd69ecc69880dcd760b94201b`
- **Certificado permanente SHA-256:** `7bf1e9fa2d6cf1468463a2990e0a0699acc7c5efac45a77070c4d084e7798290`
- **Tamanho publicado:** 823.828 bytes.

## Próxima verificação física e limites

Instalar sobre o 0.9.76, **sem desinstalar**, preferencialmente após backup manual. No dispositivo do usuário e Yamaha P-45:

1. Em Laboratório → Criação → Nova gravação, confirmar **Entrada USB-MIDI conectada** e tocar Gravar. Tocar algumas notas; verificar se **Recebidos pelo app** aumenta e se **Gravados** acompanha.
2. Se ambos permanecerem em zero, tocar **Parar → Diagnóstico USB-MIDI** e conferir se a porta de entrada está aberta, qual dispositivo está selecionado e se o contador acumulado `Mensagens recebidas` cresce ao tocar.
3. Se Recebidos aumentar e Gravados ficar zero, registrar observação (print do diagnóstico/tela) para investigar sessão/época do receptor. Se ambos aumentarem, tocar Parar, localizar a revisão à direita, testar **Salvar composição** e **Exportar tomada MIDI**, verificar o arquivo no gerenciador.
4. Se os dois botões aparecerem, mas o arquivo não for salvo, registrar o aviso exato do aplicativo e testar outra pasta local no seletor SAF, sem excluir as tomadas existentes.
5. Realme 7 5G, Lenovo Tab M9 e Yamaha P-45 ainda **não** foram validados fisicamente nesta entrega. Testes de emulador/síntese não demonstram latência ou comportamento real do cabo e portas físicas. A próxima ação dependerá dos contadores observados, sem assumir causa.

Planejamento original: [ZAI-016 — diagnóstico e plano](ZAI-016-DIAGNOSTICO-GRAVACAO-MIDI-20261213.md).
