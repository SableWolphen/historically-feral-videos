# 3D background look (test, Dec 26, 2026)

3D world behind the comic characters: sky and haze from one light-scattering model, 14,000 glowing specks and tumbling money moved on the graphics side, and a tower and city built from formulas.

1. `npm i three@0.170.0` in this folder
2. `python3 ch.py ch` draws the character, big words and captions as see-through pictures
3. `python3 -m http.server 8123`, then `node shot.js 0 150 1` draws the 3D frames into `fr/` (about 1 second each)
4. ffmpeg puts `ch/` over `fr/` and adds the sound

Test only. Not used in any scheduled video.
