# FAQ

**Is this just a prompt?** No. SKILL.md is the playbook, but `scripts/` ships
working tools: reference prober, timing grid, music synthesizer, assembler,
QC gate, manifest, unified CLI — with unit tests and CI.

**Why 110 images / 5.8 s?** That's the measured pacing of successful
faceless documentaries (~10.5 min). Both numbers are configurable.

**Why not AI video clips?** Cost, consistency, and control. Still images +
coded movement look like the genre, keep characters identical, and render
anywhere ffmpeg runs.

**My TTS has no Urdu voice.** Use the Hindi-voice fallback with natural
spoken-Urdu wording (see voice-matching reference), or Edge TTS Urdu voices
(`ur-PK-AsadNeural`). Disclose the route to your audience/client.

**File is huge at CRF 20.** Quality-first is the default because creators
asked for it. Set a size cap and the skill adapts art + bitrate, with a
pilot encode proving quality at that cap before full production.

**Can I do Hindi + English, or other pairs?** The grid is language-agnostic.
Urdu is the tuned path; other pairs work with the same slot discipline.

**Does it copy the reference?** It measures traits (fps, pacing, loudness,
style family, voice band) and produces an original story. Copying content
is explicitly against the skill's rules.
