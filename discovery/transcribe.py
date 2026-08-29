import sys, os
from faster_whisper import WhisperModel
audio_files = sys.argv[1:]
def load():
    for dev,ct in [("cuda","float16"),("cpu","int8")]:
        try:
            m = WhisperModel("large-v3", device=dev, compute_type=ct)
            print(f"[loaded large-v3 on {dev}/{ct}]", flush=True); return m
        except Exception as e:
            print(f"[{dev} failed: {e}]", flush=True)
    raise SystemExit("no backend")
m = load()
for af in audio_files:
    print(f"\n===== {os.path.basename(af)} =====", flush=True)
    segs, info = m.transcribe(af, vad_filter=True, beam_size=5)
    print(f"[lang={info.language} p={info.language_probability:.2f} dur={info.duration:.1f}s]", flush=True)
    out=[]
    for s in segs:
        line=f"[{s.start:6.2f}-{s.end:6.2f}] {s.text.strip()}"
        print(line, flush=True); out.append(line)
    open(af.replace('/audio/','/').replace('.wav','_transcript.txt'),'w').write("\n".join(out))
print("\n[DONE]", flush=True)
