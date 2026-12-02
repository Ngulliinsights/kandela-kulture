# Kandela Kulture: social graphics

A connected set for Instagram and TikTok, built from the brand system (Night, Dusk, Ash, Candle Gold; Bricolage Grotesque and DM Sans; the mark and the flame band).

```
instagram_feed/   carousel-method (7), carousel-teams (5), singles (8)   1080 x 1350
stories_reels/    5 story templates                                       1080 x 1920
tiktok/           4 series covers                                         1080 x 1920
motion/           the-lighting-loop-8s.mp4, two-ways-to-know-someone-12s.mp4, posters
profile/          2 avatars, 7 highlight covers
system/           SOCIAL_VISUAL_SYSTEM.png  (safe zones, grid rhythm, pillar map, cadence)
CAPTIONS_AND_PLAN.md   captions, alt text, hashtags, posting rhythm
source/           the scripts that generated everything
```

**Before posting.** Photo slots are placeholders: replace them with real photos only with recorded consent, a credit and alt text. Sample copy (the 14 November supper) is a template. Handles are placeholders. Check safe zones in the app: platform UI changes.

**Editing text.** The JPEGs are flattened. To change copy, edit the strings in `source/*.py` and re-run (`feed.py`, `singles.py`, `vertical.py`, `motion.py`, `system.py`). They need Python with Pillow, numpy, cairosvg and imageio-ffmpeg, and the brand asset kit unzipped to `/tmp/kit` (`kandela_assets.zip`).
