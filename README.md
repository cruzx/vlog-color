# Lucky & Cruz · Soft Film

A Codex skill for grading travel vlogs in Final Cut Pro. It softens daylight contrast, tames bright skies and neon colors, and preserves natural greens, skin tones, and shadow detail.

## Before and after

**Original on the left, Soft Film on the right.** Each of the six comparisons pairs the same frame from the original Tokyo7 video and the graded Final Cut Pro export. Both sides use identical decoding and scaling settings. No additional color processing was applied for display. Click any image to enlarge it.

### City streets · Overcast skies

Follow the roofline to see how the grade softens the bright sky while keeping the buildings and tree shadows distinct. A grade cannot recover texture that was clipped in the source.

![Two Tokyo intersections under overcast skies, before and after grading](assets/street.png)

### Night scenes · LED signs

Compare the white lettering along the bottom of the billboard in the first shot, then the blue and yellow panels in the second. The signs look softer while the buildings retain deep shadows.

![Tokyo billboards and illuminated signs at night, before and after grading](assets/night.png)

### Colored light · Violet and teal

Look at the bright patches on the violet rock face and the teal backdrop. These shots show how reducing saturation can reveal subtle color differences under intense lighting.

![Violet and teal lighting, before and after grading](assets/lights.png)

[More comparisons featuring foliage, yellow signage, and warm interiors](assets/before-after.png)

## Install in Codex

Run these commands in Terminal on macOS. The copy step skips an existing installation. If you already have the skill, review your local changes before updating it.

```sh
git clone https://github.com/cruzx/vlog-color.git
mkdir -p ~/.codex/skills
test ! -e ~/.codex/skills/lucky-cruz-soft-film && cp -R vlog-color/lucky-cruz-soft-film ~/.codex/skills/
```

Restart Codex, open a new conversation, and specify the project or FCPXML file you want to grade.

> Use $lucky-cruz-soft-film to grade my travel vlog. Keep the original project intact. Compare matching frames of people, foliage, and city streets before reviewing highlights and saturation shot by shot. Leave the video unexported.

## Tools and references

- [Grading and review checklist](lucky-cruz-soft-film/SKILL.md)
- [Five reference frames](lucky-cruz-soft-film/references/look.md) and [1,652 sets of native effect parameters](lucky-cruz-soft-film/references/tokyo.csv) from a separate two-episode project, *Tokyo Walks*. Use them as scene references. Layer numbers are specific to that edit.
- [FCPXML workflow](lucky-cruz-soft-film/references/workflow.md) and [Python utility](lucky-cruz-soft-film/scripts/grade.py). The utility uses the Python standard library to read static Color Adjustments parameters and apply selected CSV rows to a project copy. It does not control Final Cut Pro or render video.
