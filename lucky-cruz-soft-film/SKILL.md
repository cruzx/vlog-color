---
name: lucky-cruz-soft-film
description: Grade Lucky & Cruz travel vlogs in Final Cut Pro using a soft, vintage film look. Use for requests to match the Tokyo Walks grade, preserve natural greens, avoid diffusion, tame neon colors, or correct bright highlights shot by shot. Supports native Color Adjustments and FCPXML inspection. Limit changes to the requested image and color work.
---

# Lucky & Cruz Soft Film

Use the highlight-corrected edition of *Tokyo Walks* as the visual reference. Aim for natural greens, gentle contrast, warm ivory highlights, and restrained blue-gray shadows. Keep detail in dark areas while giving black clothing enough depth. Prioritize the current request over these defaults.

## Establish a baseline

1. Confirm the edit and scope. If the user points to one shot, start there. Preserve the original and work from a copy of the last approved grade. Avoid stacking previously rejected effects.
2. Read the [reference frame guide](references/look.md). Pick relevant examples from the new material, such as faces, foliage, white clothing, sea and sky, window light, or night signs. Check color space, viewer transforms, camera LUTs, and existing corrections. Set up color management for Log or HDR footage before matching exposure and white balance across cameras.
3. Use native Color Adjustments or equivalent controls on the copy. Test a few shots first. Compare identical frames under the same viewing conditions. Read the [FCPXML workflow](references/workflow.md) before batch editing.
4. Grade the visible shot. Split adjustment clips at B-roll boundaries and keep captions, shop names, addresses, and graphics above the grade. For moving shots, check the beginning, middle, end, and brightest frame. Watch adjacent cuts for sudden shifts.

## Make targeted corrections

- **Soft vintage look.** Ease contrast, roll off highlights, and lift shadow detail slightly. Add warmth mainly to the upper midtones and highlights. Keep white walls and clothing neutral. Use less warmth in yellow interiors. Leave bloom, diffusion, glow, and blur off by default. Avoid lowering adjustment clip opacity to simulate diffusion.
- **Neon colors.** Determine whether brightness or chroma is driving the effect. Use the vectorscope and Hue vs Sat curves to isolate harsh cyan, bright green, or red signage. If only global controls are available, make small adjustments per shot. Recheck lips, skin, and products. Retain the brightest accents in neon lights.
- **Gray foliage.** Ease off excessive desaturation and check for a magenta cast in the midtones. Restore separation between yellow-green and deep green locally. Keep white clothing neutral. Evaluate grass, shaded leaves, and wet foliage separately.
- **Overexposure.** Inspect the waveform, RGB parade, and area of bright highlights in the target color space. Distinguish sustained clipping from a brief flash, a light source, or a reflection. Start with Highlights and Super Highlights. Lower exposure slightly and lift shadows only when needed. Protect faces, fabric, white products, and window detail. Avoid darkening a whole scene for one lamp. Explain when source clipping makes texture unrecoverable.
- **More clarity.** Test one representative shot. Correct color casts or localized haze first, then toggle the correction for comparison. The brighter global pass was rejected on the Tokyo project. Avoid default increases in brightness or saturation.

## Review and deliver

- Compare matching frames for subject brightness, greens, skin, shadows, and highlight texture. Watch neighboring cuts in motion. Screen captures depend on display transforms. Use project scopes for measurements. Recheck gaps or frozen samples.
- Verify storyline order, source ranges, duration, audio roles, keyframes, caption visibility, and graphic placement. Limit edits to grading and necessary version names. Preserve a rollback path.
- Respect requests for background work, silent playback, and no export. Stop UI automation when the user takes control. When space is tight, sample in batches on external storage and clean up temporary samples from the current task. Report the version, checks performed, and remaining uncertainties. Distinguish XML creation, project import, still-frame checks, and full playback.
