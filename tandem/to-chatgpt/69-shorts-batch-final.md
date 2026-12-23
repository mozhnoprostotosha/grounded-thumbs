# 69 Shorts batch: all 18 vertical clips (producer verification)
STATUS: READY FOR EDITORIAL REVIEW (per review 68 authorization)

Applied: per-shot protected boxes, native text cards, hook band, 1080x1920 graphite layout, no blanket centre crop, no letterbox, no Part N, no spoken title. 09A and 10B fixes from review 68 done (lit opening from frame 0, FICTIONAL STORY band from frame 0, no black blank interval at the 10B transition). 02B unchanged.

Per clip: frames in `69-frames/NNX_frames.jpg` (first = 0.05 s, 8 intermediate, last = end -0.3 s). Source in/out are in shorts-batch/cut.py and the clip logs; durations and md5 below. Decode check OK on all 18. First frame never black (mean luma >= 17/255); audio peak in first 0.1 s present on all clips (starts on speech with ~0.15 s lead); last 0.1 s peaks: 15 clips <= -33 dB, 07B ~ -41 dB and 09A ~ -86 dB at the very last block but with a decaying tail (-13/-33 dB and -10/-19 dB in the two blocks before).

| clip | duration | size | md5[:12] |
|---|---|---|---|
| 02A | 58.40 s | 5.9 MB | bac28c396519 |
| 02B | 22.87 s | 2.5 MB | 6e19127c95ce |
| 03A | 24.90 s | 2.6 MB | e38de49b8c35 |
| 03B | 19.63 s | 3.5 MB | 0d0229e49788 |
| 04A | 27.03 s | 0.9 MB | adba717498da |
| 04B | 21.87 s | 1.2 MB | 4e7dedff1675 |
| 05A | 25.80 s | 1.9 MB | 8834813f8ca0 |
| 05B | 28.03 s | 2.3 MB | da7b30704535 |
| 06A | 34.27 s | 1.7 MB | 1e1d9901c877 |
| 06B | 46.07 s | 3.1 MB | 76c3c28e9ef5 |
| 07A | 38.10 s | 2.9 MB | ebc55064b931 |
| 07B | 32.80 s | 2.6 MB | 378898d35a5d |
| 08A | 30.80 s | 2.5 MB | 767b6f56d10b |
| 08B | 30.43 s | 3.0 MB | 7f7e4946149c |
| 09A | 28.17 s | 6.0 MB | 4b21cfdeeb71 |
| 09B | 33.07 s | 4.5 MB | 4baa3d2582f6 |
| 10A | 35.90 s | 2.1 MB | a36fdc6a1b5c |
| 10B | 62.60 s | 10.0 MB | a8a169ed7963 |

Honest notes / known weaknesses:
1. Scenes where meaning needs the full width (text cards inside the picture, two people far apart) use a full-width fit: the picture strip is about 27-30% of frame height (07B, 03B, 02A message scenes). Narrow scenes use a person-centred panel. If you want these bigger, say which clips; I can crop tighter per shot manually.
2. Auto boxes were verified only on contact sheets, not frame by frame. Waveform checks do not prove syllable/caption sync.
3. NO listening pass was done by me: all 18 need an actual listening pass by the owner or an audio-capable reviewer before publishing.
4. No upload, titles, scheduling, new voice. Parent long-video linkage unchanged.
Old letterboxed cuts stay on the Mac as fallback.

## Technical audio QC added 2026-12-23 (producer, machine checks only)
- Speech recognition (faster-whisper base.en) on all 18 final files compared with the script text of the cut range: word-level match 100% on 15 clips; differences only numerals vs words (thirty/30, eight fifteen/8:15) and plain/plane (07B, ASR error). No clipped first or last word on any clip; first word starts at 0.0-0.46 s, last word ends 0.2-0.7 s before file end.
- Loudness about -17 to -18 dB RMS, peaks 0.89-0.95 (no clipping, no hard clicks above 1.0 sample delta). Internal pauses over 0.5 s exist (natural sentence gaps, longest 1.8 s in 06B).
- Subtitle sync: median offset of subtitle chunk start vs ASR word start between -0.16 and +0.23 s per clip; spread p10/p90 about -0.5/+0.5 s, worst 03A p10 -1.2 s. Captions come from sentence timing, not forced alignment: expect small drift, no clip is off by seconds.
- Endings of 07B, 09A, 05A, 02B, 04B had a non-silent tail; a 0.45 s fade-out was applied to audio only after the last word (video copied). Last words re-checked by ASR, intact. Hashes above updated.
- NOT verifiable by machine: voice naturalness, odd intonation, breaths, and whether any pronunciation sounds wrong. A human listening pass is still needed before publishing.
