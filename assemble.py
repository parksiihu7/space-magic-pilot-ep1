#!/usr/bin/env python3
"""Assemble the three 9:16 AI clips + original BGM into the final pilot MP4.

Cuts: 12.032 s x 3 clips crossfaded by 0.6 s -> ~34.9 s total.
Overlays: English opening title card, three story beats, closing 'next episode' card.
Audio: original instrumental BGM trimmed to the cut, faded and loudness-normalised.
"""
import subprocess, os, sys

D = os.path.dirname(os.path.abspath(__file__))
FONT_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
FONT_R = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"

FPS = 24
W, H = 720, 1280
DUR = 34.896           # 3 * 12.032 - 2 * 0.6
XF = 0.6
OFF1 = 12.032 - XF     # 11.432
OFF2 = OFF1 + 12.032 - XF  # 22.864


def dt(text, size, y, t0, t1, font=FONT_R, fade=0.45, box=False, color="white"):
    ts = text.replace("\\", "\\\\").replace("'", "\u2019").replace(":", r"\:")
    a = (f"if(lt(t,{t0}),0,if(lt(t,{t0 + fade}),(t-{t0})/{fade},"
         f"if(lt(t,{t1 - fade}),1,if(lt(t,{t1}),({t1}-t)/{fade},0))))")
    parts = [
        f"fontfile={font}",
        f"text='{ts}'",
        "x=(w-text_w)/2",
        f"y={y}",
        f"fontsize={size}",
        f"fontcolor={color}",
        "shadowcolor=black@0.75",
        "shadowx=0",
        "shadowy=2",
    ]
    if box:
        parts += ["box=1", "boxcolor=black@0.38", "boxborderw=14"]
    parts.append(f"alpha='{a}'")
    parts.append(f"enable='between(t,{t0},{t1})'")
    return "drawtext=" + ":".join(parts)


texts = [
    # opening title card (scene 1)
    dt("L Y R A   V A N E", 54, 148, 0.6, 4.6, FONT_B),
    dt("E P I S O D E   O N E", 22, 232, 1.0, 4.6),
    dt("THE PRISM OF THE FORGOTTEN SKY", 23, 270, 1.0, 4.6),
    # story beat 1
    dt("Every star is a thread.", 30, 1000, 4.9, 9.8, box=True),
    # story beat 2 (scene 2)
    dt("One thread was left unwoven.", 30, 1000, 12.6, 16.5, box=True),
    dt("And tonight it answered.", 30, 1000, 17.8, 21.7, box=True),
    # story beat 3 (scene 3)
    dt("Beyond the door, something remembers her name.", 26, 1000, 24.4, 29.2, box=True),
    # end card: next episode
    dt("N E X T   E P I S O D E", 24, 930, 30.5, 34.5, box=True),
    dt("THE EYE THAT DREAMS", 42, 978, 30.5, 34.5, FONT_B, box=True),
]

graph = []
for i in range(3):
    graph.append(
        f"[{i}:v]scale={W}:{H}:flags=lanczos,setsar=1,fps={FPS},settb=AVTB,"
        f"format=yuv420p[v{i}]"
    )
graph.append(f"[v0][v1]xfade=transition=fade:duration={XF}:offset={OFF1}[x1]")
graph.append(f"[x1][v2]xfade=transition=fade:duration={XF}:offset={OFF2}[x2]")
graph.append(
    "[x2]eq=saturation=1.06:contrast=1.02,vignette=PI/5,"
    + ",".join(texts)
    + f",fade=t=in:st=0:d=0.5,fade=t=out:st={DUR - 1.0:.3f}:d=1.0[vout]"
)
graph.append(
    f"[3:a]atrim=0:{DUR:.3f},asetpts=PTS-STARTPTS,"
    f"afade=t=in:st=0:d=1.4,afade=t=out:st={DUR - 2.8:.3f}:d=2.8,"
    "loudnorm=I=-16:TP=-1.5:LRA=11[aout]"
)

graph_str = ";".join(g.replace("\n", "") for g in graph)
with open(os.path.join(D, "filter.txt"), "w", encoding="utf-8") as f:
    f.write(graph_str)

cmd = [
    "ffmpeg", "-y", "-hide_banner", "-v", "warning",
    "-i", os.path.join(D, "clips/scene1.mp4"),
    "-i", os.path.join(D, "clips/scene2.mp4"),
    "-i", os.path.join(D, "clips/scene3.mp4"),
    "-i", os.path.join(D, "bgm_raw.mp3"),
    "-filter_complex", graph_str,
    "-map", "[vout]", "-map", "[aout]",
    "-c:v", "libx264", "-profile:v", "high", "-level", "4.0",
    "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
    "-c:a", "aac", "-b:a", "160k", "-ar", "48000",
    "-movflags", "+faststart", "-shortest",
    os.path.join(D, "pilot_ep1_9x16.mp4"),
]
print(" ".join(cmd))
r = subprocess.run(cmd, capture_output=True, text=True)
sys.stderr.write(r.stderr[-4000:])
sys.exit(r.returncode)
