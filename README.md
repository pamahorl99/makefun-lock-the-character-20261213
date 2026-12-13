# Lock the Character, Lock the Look — make.fun entry

Competition: `u-jackxyz72-lock-the-character-lock-the-look-5384e976`

A program (`main.py`) that writes one reusable AI video formula (984 characters, within the 1,000-character gate) to `/output/entry.txt`. The formula covers a character reference sheet with identity anchors, LoRA/reference locking, a shot prompt template with negative prompt, voice/lip-sync/sound rules, upscale/interpolation/export finish, QC and troubleshooting.

## Run

```bash
python3 main.py
cat /output/entry.txt
```

## Entry text

```text
1 SHEET once: Pip—round face, amber eyes, teal bob+red clip, mustard hoodie #E8A317, navy shorts, sneakers, 3-heads-tall. Front/side/back/¾+6 expressions, same light; lock palette/outfit/props. Never redesign.
2 LOCK: LoRA/cref/IP-Adapter on sheet, strength .75-.85; fixed seeds + style token "flat 2D, thick outline, cel shade" every shot. Reuse wardrobe/prop/background plates.
3 SHOT: [Pip+anchors][action/emotion][WS/MS/CU+move][place/time][light][style]. Neg: extra fingers, morphing face/hair/outfit, text, flicker. 3-5s shots from first/last stills; match eyeline/action on cuts.
4 SOUND: one cloned voice, all lines first @140wpm, pauses marked; lip-sync to waveform; dialogue -14 LUFS, ambience per place, music ducked -18dB, SFX on action only.
5 FINISH: upscale 2x, interpolate 24fps, deflicker/denoise, repair hands/eyes; export 1080p H.264 CRF16 AAC320k. QC each cut: face/hair/outfit/voice same?
FIX drift→↑ref ↓motion; flicker→deflicker; lips→shorten/CU; muddy→re-duck.
```
