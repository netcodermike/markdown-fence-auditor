# Markdown Fence Auditor

Locate unmatched fenced code blocks and summarize languages used in Markdown.

![Sample run from Markdown Fence Auditor](docs/demo.webp)

## Run

Install Python 3.11 or newer. Run these commands from the repository root.

```sh
python app.py sample.json
```

Replace `sample.json` with a JSON file following the same structure. The app prints a JSON report to standard output.

Supply the Markdown text property. This scanner recognizes unindented fences or fences indented up to three spaces, using three or more backticks or tildes. Closing fences must use the same character and be at least as long. Container blocks such as lists and quotes are outside its scope.

## Verify

Run `python check.py` with Python 3.11 or newer after the build step when applicable. The check verifies the bundled scenario and confirms that an invalid input returns an error.

## Report field `untaggedLines`

Locate opening fences with no language tag, including unfinished blocks. Input files support UTF-8 with or without a byte order mark.
