"""Generates the narration with Fish Audio (fish.audio), so stage 3 needs no recording session.
Runs before align.py / voice_check.py and writes exactly the file they expect.

usage:
  python scripts/fish_tts.py <project>            generate narration.wav for projects/<name> from its script.txt
  python scripts/fish_tts.py --list               show the saved key/voice and your Fish Audio voices
  python scripts/fish_tts.py --voice              pick one of your Fish Audio voices interactively
  python scripts/fish_tts.py --voice <ref_id>     set the voice by reference id
  python scripts/fish_tts.py --model <name>       switch the Fish model (s2.1-pro is the default)
  python scripts/fish_tts.py --key                save the API key (asks once, stores it next to this script)

First run: `python scripts/fish_tts.py --key` (paste your Fish Audio API key once, it is stored in
scripts/.fish_api_key and never committed - .gitignore covers it), then `python scripts/fish_tts.py --voice`
once to choose the narrator. After that every video just runs `python scripts/fish_tts.py <project>`.
Only the Python standard library is used - nothing to install.
"""
import sys, os, json, getpass, urllib.request, urllib.error, time, pathlib

HERE = pathlib.Path(__file__).resolve().parent
KEY_FILE = HERE / ".fish_api_key"
VOICE_FILE = HERE / "fish_voice.json"
API = "https://api.fish.audio"

# Model header values accepted by /v1/tts (see docs.fish.audio). s2.1-pro is the API default.
KNOWN_MODELS = ["s2.1-pro", "s2-pro", "s2.1-pro-free", "s3-pro", "s1", "drama-3"]


def load_key():
    # the file written by --key wins: a stale FISH_API_KEY inherited by an older terminal
    # would otherwise shadow it and fail with 401 / "Invalid header value".
    if KEY_FILE.exists():
        k = KEY_FILE.read_text(encoding="utf-8").strip()
        if k:
            return k
    return (os.environ.get("FISH_API_KEY") or "").strip() or None


def load_voice():
    if VOICE_FILE.exists():
        return json.loads(VOICE_FILE.read_text(encoding="utf-8"))
    return {}


def save_voice(v):
    VOICE_FILE.write_text(json.dumps(v, indent=1), encoding="utf-8")


def api(path, key, payload=None):
    req = urllib.request.Request(
        API + path,
        data=json.dumps(payload).encode() if payload is not None else None,
        headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
        method="POST" if payload is not None else "GET",
    )
    try:
        return urllib.request.urlopen(req, timeout=300)
    except urllib.error.HTTPError as e:
        if e.code == 401:
            die("Fish Audio rejected the key (401) while listing voices. re-run: python scripts/fish_tts.py --key")
        die(f"Fish Audio returned {e.code} while listing voices.")


def die(msg):
    print(f"FAIL {msg}")
    sys.exit(1)


def set_key():
    k = getpass.getpass("Paste your Fish Audio API key (input hidden): ").strip()
    if not k:
        die("empty key")
    KEY_FILE.write_text(k, encoding="utf-8")
    print(f"key saved to {KEY_FILE}")
    print("IMPORTANT keep it private: it is already listed in the studio's .gitignore, never paste it into chat.")


def list_voices(key, public=False):
    scope = "self=false" if public else "self=true"
    with api(f"/model?{scope}&page_size=30&page_number=1&sort_by=score", key) as r:
        data = json.loads(r.read())
    items = data.get("items") if isinstance(data, dict) else data
    if items is None and isinstance(data, dict):
        items = data.get("data")
    items = items or []
    items = [m for m in items if isinstance(m, dict)]
    if not items:
        print("no voices found on your Fish Audio account.")
        print("create one at https://fish.audio (Voices -> Create, or clone one from the library),")
        print("then run: python scripts/fish_tts.py --voice")
        return []
    print(f"{'#':>2}  {'reference_id':40s} title")
    for i, m in enumerate(items):
        print(f"{i + 1:>2}  {m.get('_id', '?'):40s} {m.get('title', '?')}")
    return items


def pick_voice(key, ref_id=None):
    v = load_voice()
    if ref_id:  # set by id without listing
        v.update(reference_id=ref_id, title="(set by id)")
        save_voice(v)
    else:
        items = list_voices(key)
        if not items:
            print("falling back to the public Fish Audio library (self=false):")
            items = list_voices(key, public=True)
        if not items:
            return
        n = input("number of the voice to use for narration: ").strip()
        try:
            m = items[int(n) - 1]
        except (ValueError, IndexError):
            die("not a number from the list")
        v.update(reference_id=m["_id"], title=m.get("title", "?"))
        save_voice(v)
    v.setdefault("model", "s2.1-pro")
    v.setdefault("speed", 1.0)
    save_voice(v)
    print(f"voice saved to {VOICE_FILE}: {v['title']} ({v['reference_id']}), model {v['model']}, speed {v['speed']}")


def generate(project):
    key = load_key()
    v = load_voice()
    if not key:
        die("no API key stored. run: python scripts/fish_tts.py --key")
    if not v.get("reference_id"):
        die("no voice chosen. run: python scripts/fish_tts.py --voice")
    root = pathlib.Path.cwd()
    script_path = root / "projects" / project / "script.txt"
    if not script_path.exists():
        die(f"{script_path} not found (run from the template folder, project must exist)")
    text = script_path.read_text(encoding="utf-8").strip()
    if not text:
        die(f"{script_path} is empty")
    out_dir = root / "projects" / project / "audio"
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / "narration.wav"
    if out.exists():
        print(f"overwriting {out} (a previous narration is replaced)")
    model = v.get("model", "s2.1-pro")
    body = {
        "text": text,
        "reference_id": v["reference_id"],
        "format": "wav",
        "sample_rate": 44100,
        "normalize": True,
        "chunk_length": 300,
        "latency": "balanced",
        "prosody": {"speed": float(v.get("speed", 1.0)), "volume": 0},
    }
    attempt = 0
    while True:
        try:
            req = urllib.request.Request(
                API + "/v1/tts",
                data=json.dumps(body).encode(),
                headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json", "model": model},
                method="POST",
            )
            with urllib.request.urlopen(req, timeout=300) as r:
                audio = r.read()
            break
        except urllib.error.HTTPError as e:
            detail = ""
            try:
                detail = json.loads(e.read()).get("message", "")
            except Exception:
                pass
            if e.code == 401:
                die(f"Fish Audio rejected the key (401). {detail} re-run: python scripts/fish_tts.py --key")
            if e.code == 402:
                die(f"out of Fish Audio credits (402). {detail} top up at https://fish.audio, then re-run.")
            if e.code == 503 and attempt < 3:
                attempt += 1
                print(f"Fish Audio is overloaded (503), retry {attempt}/3 in 20 s...")
                time.sleep(20)
                continue
            die(f"Fish Audio returned {e.code}. {detail}")
        except urllib.error.URLError as e:
            die(f"cannot reach api.fish.audio: {e.reason}")
    if len(audio) < 1000:
        die(f"Fish Audio returned suspiciously little audio ({len(audio)} bytes) - check the voice and text")
    out.write_bytes(audio)
    words = len(text.split())
    print(f"narration.wav written: {len(audio) / 1e6:.1f} MB, script {words} words, voice {v.get('title')}, model {model}, speed {body['prosody']['speed']}")
    print("next (the auto-drive chain):")
    print(f"  .venv/Scripts/python scripts/align.py projects/{project}/audio/narration.wav projects/{project}/script.txt projects/{project}/words.json")
    print(f"  .venv/Scripts/python scripts/voice_check.py projects/{project}/audio/narration.wav projects/{project}/words.json")
    print("if voice_check says the pace is under 160 words/min, raise speed and regenerate:")
    print(f"  python scripts/fish_tts.py --set-speed 1.1 && python scripts/fish_tts.py {project}")


def set_speed(speed):
    v = load_voice()
    v["speed"] = speed
    save_voice(v)
    print(f"speed saved: {speed}")


def main():
    a = sys.argv[1:]
    if not a or a[0] in ("-h", "--help", "help"):
        print(__doc__)
        return
    if a[0] == "--key":
        set_key()
        return
    key = load_key()
    if key and a[0] == "--list":
        v = load_voice()
        print(f"key: stored ({KEY_FILE.name})")
        print(f"voice: {v.get('title', 'NOT SET')} reference_id={v.get('reference_id', 'NOT SET')} model={v.get('model', 's2.1-pro')} speed={v.get('speed', 1.0)}")
        list_voices(key)
        return
    if a[0] == "--voice":
        if not key:
            die("no API key stored. run: python scripts/fish_tts.py --key")
        pick_voice(key, a[1] if len(a) > 1 else None)
        return
    if a[0] == "--model":
        if len(a) < 2 or a[1] not in KNOWN_MODELS:
            die(f"model must be one of: {', '.join(KNOWN_MODELS)}")
        v = load_voice()
        v["model"] = a[1]
        save_voice(v)
        print(f"model saved: {a[1]}")
        return
    if a[0] == "--set-speed":
        try:
            set_speed(float(a[1]))
        except (IndexError, ValueError):
            die("usage: python scripts/fish_tts.py --set-speed 1.1")
        return
    generate(a[0])


if __name__ == "__main__":
    main()
