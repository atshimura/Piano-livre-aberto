#!/usr/bin/env python3
"""ZAI-016 targeted real Android UI: empty-take explanation, synthetic
MIDI receiver, save project, restart, SAF .mid export and roundtrip.
No physical piano or user files; never claim hardware was validated.
"""
import json, time, subprocess
from pathlib import Path
from emulator_ui import adb, tap_text, wait_for_text, dump, screenshot

P="br.org.pianolivre.opensource"
ACT=P+"/br.org.pianolivre.MainActivity"
STAGES=["home","recording","paused","review","saved"]

def process_id():
 return subprocess.run(["adb","shell","pidof",P],
  capture_output=True,text=True,timeout=10).stdout.strip()

def launch(*flags):
 adb("shell","am","force-stop",P)
 adb("logcat","-c")
 argv=["shell","am","start","-W","-n",ACT,"--es","creation_label","zai016"]
 for flag in flags:argv.extend(["--ez",flag,"true"])
 adb(*argv)
 for _ in range(60):
  pid=process_id()
  if pid.isdigit():return pid
  time.sleep(.15)
 raise AssertionError("No process spawned")

def wait_log(needle,pid,seconds=70):
 end=time.monotonic()+seconds;last=""
 while time.monotonic()<end:
  last=adb("logcat","-d","--pid="+pid,"-v","brief")
  if needle in last:return last
  if "FATAL EXCEPTION" in last or not process_id():
   raise AssertionError("App stopped during "+needle+": "+last[-9000:])
  time.sleep(.3)
 raise AssertionError("Timed out "+needle+": "+last[-4000:])

def proof(file):
 return json.loads(adb("shell","run-as",P,"cat","cache/"+file))

def picture(name):
 screenshot(name)
 assert Path(name).read_bytes().startswith(b"\x89PNG\r\n\x1a\n"),name

try:
 adb("shell","wm","size","1280x720")
 adb("shell","wm","density","240")
 adb("shell","svc","wifi","disable")
 adb("shell","svc","data","disable")
 pid=launch("creation_selftest","creation_recording_fast")
 results={}
 for stage in STAGES:
  wait_log("CREATION_STAGE "+stage,pid)
  picture("zai016-"+stage+".png")
  results[stage]={"screenshot":"zai016-"+stage+".png"}
  adb("shell","run-as",P,"touch","cache/creation-next")
 completed=wait_log("CREATION_SELFTEST_PASS",pid)
 results["saved_proof"]=proof("creation-proof.json")
 assert "synthetic=true" in completed
 assert results["saved_proof"]["id"] and results["saved_proof"]["checks"]>=10
 # New process with same sandbox data, Android SAF picker must genuinely open.
 pid=launch("creation_export_selftest")
 wait_log("CREATION_EXPORT_PICKER_LAUNCH",pid)
 end=time.monotonic()+35
 while time.monotonic()<end:
  if any(n.attrib.get("package")=="com.android.documentsui" for n in dump().iter("node")):break
  time.sleep(.3)
 else:raise AssertionError("Android document picker did not open")
 picture("zai016-export-picker.png")
 tap_text(["Save","SAVE","Salvar","SALVAR"],exact=True)
 wait_log("CREATION_SAF_EXPORT_PASS",pid,seconds=70)
 results["export_proof"]=proof("creation-export-proof.json")
 assert results["export_proof"]["safReadBack"] is True
 assert results["export_proof"]["notes"]==4
 assert results["export_proof"]["bytes"]>24
 picture("zai016-export-complete.png")
 Path("zai016-midi-ui-report.json").write_text(json.dumps(results,ensure_ascii=False,indent=2),encoding="utf-8")
 print("ZAI016_RECORDING_SAVING_EXPORT_PASS empty=true midiReceiver=true save=true SAF=true notes=4",flush=True)
finally:
 for cmd in [
 ("shell","am","force-stop",P),
 ("shell","wm","size","reset"),
 ("shell","wm","density","reset")
 ]:
  subprocess.run(["adb",*cmd],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=20,check=True)
