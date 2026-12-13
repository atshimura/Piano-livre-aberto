#!/usr/bin/env python3
"""ZAI-016: ensure a running clock cannot silently masquerade as captured MIDI."""
from pathlib import Path
base=Path(__file__).resolve().parents[1]/"app/src/main/java/br/org/pianolivre"
screen=(base/"MusicCreationScreen.java").read_text(encoding="utf-8")
main=(base/"MainActivity.java").read_text(encoding="utf-8")
selftest=(base/"CreationSelfTest.java").read_text(encoding="utf-8")
recorder=(base/"MidiTakeRecorder.java").read_text(encoding="utf-8")
checks=0
def require(source,substring):
 global checks
 checks+=1
 assert substring in source, f"Missing safeguard: {substring}"
def reject(source,substring):
 global checks
 checks+=1
 assert substring not in source, f"Unsafe implementation: {substring}"
for token in (
 'recordingReceivedBaseline=a.receivedMessages',
 'recordingReceptionStatus.setTag("creation-midi-reception-live")',
 'Recebidos pelo app: ',
 'Gravados: ',
 'take.eventCount()==0)showEmptyCaptureDiagnosis()',
 'showEmptyCaptureDiagnosis()',
 'Gravação sem eventos MIDI',
 'O cronômetro avançou, mas o aplicativo não recebeu mensagens MIDI',
 'nenhum evento foi preservado nesta tomada',
 'Salvar e Exportar ficam indisponíveis enquanto não houver dados MIDI',
 '.setPositiveButton("Diagnóstico USB-MIDI"',
 '.setNegativeButton("Voltar à revisão",null)',
 'scroll.scrollTo(0,0)',
 '"review".equals(rightContext)',
 'Salvar composição ou Exportar tomada MIDI',
 'save.setEnabled(review&&take.eventCount()>0)',
 'export.setEnabled(review&&take.eventCount()>0)',
 'persistJournalDelta()',
 'store.save(',
 'a.exportCreationTake(',
 'source.markSaved()',
 'A composição não foi salva. O trecho e o diário foram preservados',
):
 require(screen,token)
for token in (
 'screens.captureCreationMidi(', 'decoder.feed(',
 'handler.post(()->{', 'receivedMessages++',
 'void showMidiDiagnostics()', 'Mensagens recebidas: ',
):
 require(main,token)
for token in (
 'state!=State.RECORDING','inputEpoch!=epoch','int eventCount()',
 'state=State.REVIEW', 'MAX_EVENTS'
):
 require(recorder,token)
for token in (
 'empty recording shows explicit diagnostic',
 'recorded MIDI enables saving',
 'recorded MIDI enables exporting',
 'final android.media.midi.MidiReceiver input=a.createReceiver',
):
 require(selftest,token)
reject(screen,'take.discard();if(take.eventCount()==0)')
reject(screen,'if(take.eventCount()==0)take=null')
reject(screen,'setEnabled(true);discard.setEnabled(true);')
print(f"ZAI016_RECORDING_DIAGNOSTIC_CONTRACT_PASS checks={checks}")
