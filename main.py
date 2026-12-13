import os
ENTRY = '1 SHEET once: Pip—round face, amber eyes, teal bob+red clip, mustard hoodie #E8A317, navy shorts, sneakers, 3-heads-tall. Front/side/back/¾+6 expressions, same light; lock palette/outfit/props. Never redesign.\n2 LOCK: LoRA/cref/IP-Adapter on sheet, strength .75-.85; fixed seeds + style token "flat 2D, thick outline, cel shade" every shot. Reuse wardrobe/prop/background plates.\n3 SHOT: [Pip+anchors][action/emotion][WS/MS/CU+move][place/time][light][style]. Neg: extra fingers, morphing face/hair/outfit, text, flicker. 3-5s shots from first/last stills; match eyeline/action on cuts.\n4 SOUND: one cloned voice, all lines first @140wpm, pauses marked; lip-sync to waveform; dialogue -14 LUFS, ambience per place, music ducked -18dB, SFX on action only.\n5 FINISH: upscale 2x, interpolate 24fps, deflicker/denoise, repair hands/eyes; export 1080p H.264 CRF16 AAC320k. QC each cut: face/hair/outfit/voice same?\nFIX drift→↑ref ↓motion; flicker→deflicker; lips→shorten/CU; muddy→re-duck.'

def main():
    out = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt")
        os.makedirs(os.path.dirname(out), exist_ok=True)
    assert 1 <= len(ENTRY) <= 1000 and ENTRY.strip()
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
