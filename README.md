# My-Projects-In-Python
Welcome to my projects in python and py-modules!

## Conversation Context Archive (Base64)

This is a compact summary of the project-related conversation context, not a verbatim transcript. Base64 is an encoding format, not encryption.

```text
UHJvamVjdCBjb252ZXJzYXRpb24gY29udGV4dDogVGhpcyByZXBvc2l0b3J5IGNvbnRhaW5zIHRoZSB1c2VyJ3MgUHl0aG9uIGdhbWVzLCB0b29scywgVGtpbnRlciBpbnRlcmZhY2VzLCBzaW11bGF0aW9ucywgYW5kIGhhcm1sZXNzIHByYW5rcy4gVGhlIHVzZXIgZW5qb3lzIGFkZGluZyB2YXJpZWQgcHJvamVjdHMgdG8gR2l0SHViIGFuZCBwcmVmZXJzIGNvbmNpc2UgZnJpZW5kbHkgdXBkYXRlcyBpbiBSdXNzaWFuLiBSZWNlbnQgZ2FtZSBkaXJlY3Rpb24gbW92ZWQgZnJvbSBSUEdzIHRvIGFyY2FkZSBnYW1lcy4gQSBUa2ludGVyIFNwYWNlIFNob290ZXIgYW5kIGFuIGludGVyYWN0aXZlIGdyYXBoaWNhbCBXYXRlciBTaW11bGF0b3IgYXJlIG5vdyBpbmNsdWRlZC4gVGhlIFdhdGVyIFNpbXVsYXRvciB1c2VzIGEgc2ltcGxlIGNlbGx1bGFyIGF1dG9tYXRvbjogcG91ciBhbmQgZXJhc2Ugd2F0ZXIgd2l0aCB0aGUgbW91c2UsIHBhdXNlIHdpdGggU3BhY2UsIGNsZWFyIHdpdGggQywgYW5kIGFkanVzdCBicnVzaCBzaXplIHdpdGggcGx1cy9taW51cy4gS2VlcCB0aGlzIGFyY2hpdmUgaW4gUkVBRE1FLm1kIGFuZCB1cGRhdGUgaXQgd2hlbiB1c2VmdWw7IGl0IGlzIGEgY29tcGFjdCBzdW1tYXJ5LCBub3QgYSB2ZXJiYXRpbSB0cmFuc2NyaXB0LiBCYXNlNjQgaXMgZW5jb2RpbmcsIG5vdCBlbmNyeXB0aW9uLg==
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