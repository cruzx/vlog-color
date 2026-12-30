# Grading a Final Cut Pro project copy

Run these commands from the skill directory with Python 3. The script uses only the standard library. Use a plain `.fcpxml` file. For an `.fcpxmld` bundle, first locate `Info.fcpxml` and check relative media paths. Never write directly to a Final Cut Pro library database.

## 1. Inspect the existing grade

The utility recognizes the native Color Adjustments effect by UID and reads 14 static parameters. If the effect is absent, add it to a project copy in Final Cut Pro or grade manually. Inspect keyframes, masks, compound clips, mixed color spaces, and unfamiliar plug-ins before deciding which layers to edit.

```sh
python3 scripts/grade.py input.fcpxml current.csv
```

The `project` column gives the project order. The `layer` column gives the order of compatible effects within that project. Both start at 1. The `offset` and `duration` fields preserve the original parent element's timing. They may differ from timeline timecode. Check the source clip, visible interval, and enabled state for each layer.

## 2. Prepare the changes

Copy the header and selected rows from `current.csv` into `edits.csv`. Preserve the first four columns. Enter absolute values for the parameters you want to change. Blank cells retain their existing values.

Use only rows extracted from the same unchanged input file. The Tokyo reference CSV illustrates scene-specific settings. Never apply the entire table to another edit, even when the layer numbers and durations match.

## 3. Write and verify a copy

```sh
python3 scripts/grade.py input.fcpxml review.fcpxml --apply edits.csv
python3 scripts/grade.py review.fcpxml verified.csv
```

The script refuses to overwrite existing output files. It appends “Soft Film” to the names of affected projects and events. Keep the original and check for UID conflicts during import.

Compare the re-read values against the intended changes. Validate the XML against the matching local DTD. Check media paths, video and audio timing, and caption state. Compare XML elements and attributes because serialization may change formatting.

The script does not control Final Cut Pro or render video. Report that a grade has been applied in Final Cut Pro only after importing the copy and checking it there.
