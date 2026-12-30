# Tokyo Walks reference frames

These Final Cut Pro viewer captures and the settings in `Tokyo_Duo_Highlights29.fcpxml` come from the English-language edition of *Tokyo Walks*, dated December 29, 2026. Project and layer numbers match the one-based indices in [tokyo.csv](tokyo.csv). The first three frames come from the Soft Film pass and retained the same settings through highlight correction. The last two come from the final highlight pass. Use the captures for visual guidance only. They cannot establish absolute color values.

| Project / layer | Scene | What to look for |
| --- | --- | --- |
| 1 / 1 | [Shichirigahama](frames/Mutedshore.png) | Soft blue sky, distinct water reflections, and separation between dark clothing and the seawall. |
| 2 / 256 | [Leaves after rain](frames/Mutedleaf.png) | Silvery green surfaces, green shadows, and small yellow flowers that stay subdued. |
| 2 / 263 | [Coffee roastery](frames/Mutedroast.png) | Warm copper without an orange cast. Check light clothing and window light for excess cyan. |
| 1 / 60 | [Temple roof in Asakusa](frames/Lighttower.png) | Control the white peak in the broad sky while preserving detail under the eaves. |
| 2 / 609 | [White parade costume](frames/Lightwhite.png) | Protect faces and fabric, retain red in the background, and preserve intentional white makeup. |

Other useful examples include a night scene at 1 / 14, a red sign at 1 / 26, and a coffee roaster in low light at 2 / 314.

Read the CSV by column name. The values are absolute native effect settings. `EV` means exposure, `black` means black point, and `super_highlights` controls the brightest highlights. The prefixes `high`, `mid`, and `shadow` identify the tonal range. The suffixes `w` and `t` mean warmth and tint.

## How the Tokyo grade evolved

These changes describe the steps that produced the final settings. Applying them again would double the corrections.

- **Natural Green to Soft Film.** Saturation fell by about 3–9 native units depending on the shot. Reductions generally stayed within 4 units for dialogue and 5 for foliage. Final saturation was +2 for the leaves and −22 for the opening beach shot.
- **Highlight correction.** The editor adjusted 100 shots across the two episodes, 59 in the first and 41 in the second. Those counts are specific to this edit. Light, medium, and strong passes reduced Highlights by 9, 16, and 23 units, reduced Super Highlights by 13, 22, and 31, and raised Shadows by 1, 2, and 3 respectively. Light corrections left exposure unchanged. A few brightly lit portraits needed about −0.21 EV.
- **New footage.** Check exposure and color management first. Start with smaller moves. Back off if skin turns muddy, foliage goes gray, windows look dull, or signs lose tonal separation.
