# My-Projects-In-Python
Welcome to my projects in python and py-modules!

## Conversation Context Archive (Base64)

This is a compact summary of the project-related conversation context, not a verbatim transcript. Base64 is an encoding format, not encryption.

```text
UHJvamVjdCBjb252ZXJzYXRpb24gY29udGV4dDogVGhlIHVzZXIgbWFpbnRhaW5zIGEgUHl0aG9uIHByb2plY3QgY29sbGVjdGlvbiBvbiBHaXRIdWIsIGVuam95cyBhZGRpbmcgdmFyaWVkIFRraW50ZXIgc2ltdWxhdGlvbnMgYW5kIGdhbWVzLCBhbmQgcHJlZmVycyBjb25jaXNlIFJ1c3NpYW4gdXBkYXRlcy4gUmVjZW50IFVJIHByb2plY3RzIGluY2x1ZGUgV2F0ZXIgU2ltdWxhdG9yIChjZWxsdWxhci1hdXRvbWF0YSB3YXRlciksIFNpbmUgV2F2ZSBWaXN1YWxpemVyIChhbmltYXRlZCBzaW5lIGdyYXBoKSwgYW5kIFNpbmUgV2F0ZXIgU2ltdWxhdG9yIChjZWxsdWxhciB3YXRlciB3aXRoIGEgdHJhdmVsbGluZyBzaW5lLXdhdmUgY3VycmVudDsgYWRqdXN0YWJsZSBhbXBsaXR1ZGUsIGZyZXF1ZW5jeSwgYW5kIHBoYXNlKS4gS2VlcCB0aGlzIGNvbXBhY3QgQmFzZTY0IGNvbnRleHQgYXJjaGl2ZSBvbmx5IGluIFJFQURNRS5tZCwgbm90IGluIHNvdXJjZSBmaWxlcy4gQmFzZTY0IGlzIGVuY29kaW5nLCBub3QgZW5jcnlwdGlvbi4=
```

## Uploading standalone files

Use `Tools/github_file_uploader.py` to upload a local file into this repository without manually opening the GitHub website.

The script uses only Python's standard library. Create a GitHub token with permission to write to the target repository, then store it in the `GITHUB_TOKEN` environment variable. Do not paste tokens into the script or commit them.

Example:

```bash
python Tools/github_file_uploader.py ./my_file.txt --repo Ty645yyg/My-Projects-In-Python --path Uploads/my_file.txt --message "Add my file"
```

The uploader can create a new file or update an existing one. It prints the resulting GitHub file URL and commit SHA.


## Simulations

- [Water Simulator](UI/water_simulator.py) — interactive Tkinter water simulation. Pour water with the left mouse button, erase with the right button, pause with Space, clear with C, and adjust the brush with +/-.

- [Sine Wave Visualizer](UI/sine_wave_visualizer.py) — animated graph of y = A · sin(f · x + phase), with keyboard controls for amplitude, frequency, and phase.

- [Sine Water Simulator](UI/sine_water_simulator.py) — cellular water simulation with a travelling sine-wave current; adjust wave amplitude, frequency, and phase while pouring water.
