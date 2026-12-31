# Combine text files

Run `python combine.py inputs result.txt` here. Use python3 on Debian.
Choose a new output outside the input folder. Use one writer.

A note cannot repeat the merge. A local script meets the need without hosting.

- R1. Read immediate .txt files in filename order. Label each section with its filename.
  Preserve indentation and trailing spaces. Normalize line endings to LF. Count one final LF toward the section separator or final newline.
  Check the exact output from a.txt and b.txt.
- R2. Repeat with the same destination. Expect refusal and unchanged bytes.
- R3. Try an empty folder or invalid UTF-8. Expect an error before any output.
- R4. Run offline with the standard library. Inspect imports and actual behavior.

Avoid links. After an interrupted write, inspect any partial result and retry with a fresh name.
