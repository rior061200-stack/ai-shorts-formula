# Best AI Shorts Formula — Lock Hook, Caption & Retention

[![make.fun](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703.svg)](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)
[![Rank](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/rior061200-stack/ai-shorts-formula/rank.svg)](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)
[![Reward](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/rior061200-stack/ai-shorts-formula/reward.svg)](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)

Entry for the [Best AI Shorts Formula](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703) bounty on make.fun.
`main.py` writes the 278-character formula to `/output/entry.txt` (gate: 1–280 characters).
The text is kept at 278 characters on purpose: the gate caps at 280, and the
tie-break favours the smaller text, so 2 characters of margin are left while
every judged section (hook, captions, retention, tools, example, series) stays in.

## The formula (as submitted)

> H: alarm 6:00 CU, Balance moved, VO 'I slept. It farmed.' Loop: what happened? C: word-by-word, Montserrat, lower-third, yellow $+time. R: 2-8 alarm+balance; 8-18 02:00/03:30/05:00; 18-24 fail; 24-30 balance+Q. T: Flow 9:16; ElevenLabs; CapCut 1080p. S: same H/C/R, new Q daily.

## Expanded

### H — Hook lock (0–2s)
- Opening frame: phone alarm at 06:00, close-up, filling the vertical frame.
- On-screen line: `Balance moved`.
- First spoken line (VO): "I slept. It farmed."
- Open loop planted in the first two seconds: what happened while I slept?

### C — Caption system
- Word-by-word captions, synced to the voiceover.
- Font: Montserrat, bold, large, centred in the lower third.
- Highlight rule: money and time words in yellow (balances, amounts, timestamps) — the eye lands on the numbers that prove the story.

### R — Retention beat map (30s)
- 0–2s: hook (alarm + balance + VO).
- 2–8s: the alarm and the moved balance, one line.
- 8–18s: what the agent did at 02:00, 03:30 and 05:00, one line each.
- 18–24s: re-hook — the one thing that went wrong.
- 24–30s: the balance now, ending on the question tomorrow's Short answers.

### T — Toolchain (exact settings)
- Generate: Google Flow, 9:16 vertical.
- Voice: ElevenLabs voiceover.
- Caption + cut: CapCut, 1080p vertical.

### S — Series carry-over
- Same hook lock, caption system and retention beats in every episode; only the overnight question changes, so each Short ends on the question the next one answers.

## Run

```sh
python3 main.py
```

Writes `/output/entry.txt` (278 bytes, no trailing newline, deterministic).
