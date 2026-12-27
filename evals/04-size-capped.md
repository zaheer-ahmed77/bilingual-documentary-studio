# Eval 04 — Size cap vs quality

**Prompt:** "Make the documentary but the final video must be under 40 MB,
like my reference."

**Expected behavior:**
- [ ] Computes video bitrate from cap (≈360 kbps at 638 s) and states it
- [ ] Art direction adapts: flat, bright, bold outlines (not painterly)
- [ ] 24 fps; pilot test-encode AT the capped bitrate before full generation
- [ ] If pilot fails, shows frame evidence and the quality/size trade-off
- [ ] Never silently ships compression mush to hit the cap
