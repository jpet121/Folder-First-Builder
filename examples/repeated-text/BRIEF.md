# Repeated text example

Synthetic need: combine a set of supplied UTF-8 text files in deterministic filename order, with source labels, without overwriting an earlier result.

R1: Each source appears exactly once in filename order with its filename label. Known-answer fixture checks exact output.
R2: An existing output is preserved on repeat execution. Collision fixture compares the old bytes.
R3: Empty input or invalid UTF-8 fails visibly before producing output. Error fixtures inspect output absence.
R4: No model call or network connection is needed for an ordinary run. Inspect the standard-library-only script and execute it with synthetic inputs.

Selection: a folder plus a small script. A document alone cannot perform repeated exact file combination; a web application adds no necessary behavior. The requirement for repeated deterministic processing justifies code.

Credible failures: accidental output as input, duplicate run, malformed input, interruption. Mitigation: output must be outside the input folder, all inputs decode before writing, exclusive output creation. An interruption may leave a partial output; inspect it and use a new output name rather than overwriting history. One writer only.

Run: `python combine.py inputs result.txt` or `python3 combine.py inputs result.txt`. Only immediate *.txt files are combined; subfolders are not traversed. This example is unrelated to fetching YouTube captions.

Evidence: executed known-answer, collision, empty-input, invalid-text and output-location fixtures. Native Debian execution and user intended-use validation are unperformed.
