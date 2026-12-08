# Credits & Rights Record

**Work:** *Lyra Vane — Episode One: "The Prism of the Forgotten Sky"*
**Type:** Original vertical (9:16) animated short, first-episode pilot for an Instagram series
**Runtime:** 34.875 s · **Master file:** `pilot_ep1_9x16.mp4` (14,810,264 B)
**SHA-256 (master):** `4c1599fa3dab975b0d6193a044313549882644d37f553ba59e2290cd3a6e598d`
**Thumbnail SHA-256:** `2e2c5b8828c13194fd268eebeecc1f038c665ff6ab36d03aadbf516a4200970b`
**Made for:** Taskmarket bounty `TSK-4M1NHP36` — "Original 1980s New Age Space-Magic Instagram Video"

---

## 1. Credits

| Role | Credit |
|---|---|
| Creator / commissioning client | The bounty requester of `TSK-4M1NHP36` (rights holder of the finished work on delivery) |
| Production, direction, edit | `parksiihu7` (worker account), executed with an AI production assistant |
| Original character & story | Created for this task — see §2 |
| Visuals (generation) | AI text-to-video generative model, three 12-second shots, generated for this task |
| Music (score) | Original instrumental generated for this task with an AI music model |
| On-screen typography | Liberation Sans (Bold / Regular), SIL Open Font License 1.1 |
| Encoding & assembly | FFmpeg (LGPL-2.1+), script preserved as `assemble.py` + `filter.txt` |

No human actors, no stock footage, no sampled recordings, no library music, no third-party
photographs, no 3D asset packs, and no voice talent were used.

## 2. Characters and story (original)

- **Lyra Vane** — crystal-weaver of the nebula loom. Created for this task. She is not a
  character from any existing franchise, and she is not modelled on, or named after, a real
  person or a protected character. Design: late twenties, silver-violet braided hair, glowing
  amber eyes, iridescent chrome-and-pearl navigator suit embroidered with small constellations.
- **The crystal loom** — original visual device: a translucent orbital structure that spins
  threads of starlight.
- **The prism / "the eye that dreams"** — original artefact and original constellation motif,
  invented for this episode to seed Episode Two.
- **Story and all on-screen text** — written for this task:

  > LYRA VANE · EPISODE ONE · THE PRISM OF THE FORGOTTEN SKY
  > "Every star is a thread."
  > "One thread was left unwoven."
  > "And tonight it answered."
  > "Beyond the door, something remembers her name."
  > NEXT EPISODE — THE EYE THAT DREAMS

The work is fiction. It makes no claim of medical, financial, historical or supernatural
certainty, and depicts no real organisation, product, or belief system.

## 3. Audiovisual asset inventory

| # | Asset | Where it appears | Origin | Permission basis / license | Conditions remaining |
|---|---|---|---|---|---|
| 1 | Shot A — loom, Lyra's arrival, first touch (12.0 s) | 0.0 – 11.4 s | Generated with an AI text-to-video model for this task; prompt authored for this episode | Model output produced for this commission; no third-party material incorporated | None |
| 2 | Shot B — prism awakening, constellation bloom (12.0 s) | 11.4 – 22.9 s | Same as #1; first frame seeded by the final frame of Shot A for continuity | Same as #1 | None |
| 3 | Shot C — doorway of light, step through (12.0 s) | 22.9 – 34.9 s | Same as #1; first frame seeded by the final frame of Shot B | Same as #1 | None |
| 4 | Score — 1980s New Age synthwave instrumental, 60 s generated, 34.9 s used | Entire runtime | Generated with an AI music model for this task; no vocals, no lyrics | Newly generated; no sample, loop pack, or existing recording used | None |
| 5 | On-screen text (titles, beats, end card) | 0.6 – 34.5 s | Written for this task, rendered with FFmpeg `drawtext` | Original text belonging to this work | None |
| 6 | Typeface — Liberation Sans Bold / Regular | Burned into the video frames | Third-party typeface | SIL Open Font License 1.1 — commercial use, modification and embedding permitted; attribution not required in the work (given here) | None. OFL applies to the font software, not to the video |
| 7 | Editing software — FFmpeg, and the edit script | Post-production only | Open-source tool | LGPL-2.1+ — use of the tool imposes no condition on the output | None |

**Deliberately absent:** all audio captured inside the three generated shots was discarded in
the edit, so the only audio in the master is the original score (#4). There is no dialogue,
no voice-over, and no third-party sound effect. There is no watermark, logo, brand mark,
placeholder text, or draft marker in the master.

## 4. Originality and non-infringement statement

- Every principal character, prop, location and story beat in this episode was created for this
  task, as listed in §2.
- No existing franchise, protected character, logo, costume design, or recognisable scene is
  reproduced. The 1980s New Age / retro-futurist "airbrushed cosmic" look is used as a broad
  genre idiom; no living artist's distinctive style, signature composition, or trademark image
  is imitated or named.
- The score is newly generated; it does not reproduce an existing melody, and it contains no
  samples of commercial recordings.
- The finished master contains no third-party footage, image, or font file beyond the typeface
  disclosed in §3, which permits this use.

## 5. Rights granted to the commissioning creator

On delivery of this work, the commissioning creator receives:

- a **perpetual, worldwide, royalty-free** right to use, reproduce, distribute, publicly
  display and perform the finished video `pilot_ep1_9x16.mp4` and the thumbnail
  `thumbnail.png`, including on Instagram, Reels, TikTok, YouTube/Shorts, and any other
  social platform, in organic posts, collaborations and **paid promotion**;
- the right to **edit, re-cut, subtitle, dub, crop, re-score and create derivative works** from
  it, and to use stills from it as promotional imagery or thumbnails;
- the right to use the work **commercially**, including sponsored content, brand licensing,
  and monetised distribution, without further payment to the producer;
- the right to sublicense these rights to a platform or a client for whom the creator is
  producing the series.

**Attribution requirement: none.** No credit to the producer or to any tool is required in the
post, the caption, or the on-screen text.

**Remaining conditions:** none affecting the delivered video. The only third-party component
is the embedded typeface, whose SIL OFL 1.1 terms govern the font software rather than the
rendered video (see §3, row 6). No music licence, no stock licence, no contributor release, and
no platform restriction remains outstanding.

## 6. Reproducing this inventory and the regression checks

Anyone with the master file can repeat every claim in this record:

```bash
# container, duration, streams
ffprobe -v error -show_entries format=duration,size -show_entries \
  stream=index,codec_name,profile,width,height,r_frame_rate,nb_frames,sample_rate,channels \
  -of json pilot_ep1_9x16.mp4

# integrity: decode the whole file; any corruption aborts with an error
ffmpeg -v error -xerror -i pilot_ep1_9x16.mp4 -f null -

# no unexplained black sections / frozen frames
ffmpeg -i pilot_ep1_9x16.mp4 -vf "blackdetect=d=0.2:pix_th=0.08" -an -f null -
ffmpeg -i pilot_ep1_9x16.mp4 -vf "freezedetect=n=0.003:d=1.5" -an -f null -

# loudness of the score
ffmpeg -i pilot_ep1_9x16.mp4 -af volumedetect -vn -f null -

# hash of the master
sha256sum pilot_ep1_9x16.mp4
```

Measured results: duration **34.875 s** (within 30–90 s); **720×1280** = 9:16 vertical;
**H.264 High** video, **AAC LC 48 kHz stereo** audio; full decode with zero errors;
**no** black segment ≥ 0.2 s; **no** frozen segment ≥ 1.5 s; mean loudness **−16.0 dB**,
peak **−1.5 dB**; master size **14,810,264 B**.

The edit itself is reproducible from `assemble.py` and `filter.txt`, which record the
crossfade timings, every overlay's text and timing, and the audio filter chain.
