# My-Projects-In-Python
Welcome to my projects in python and py-modules!

## Conversation Context Archive (Base64)

This is a compact summary of the project-related conversation context, not a verbatim transcript. Base64 is an encoding format, not encryption.

```text
UHJvamVjdCBjb252ZXJzYXRpb24gY29udGV4dDogVGhpcyByZXBvc2l0b3J5IGNvbGxlY3RzIHRoZSB1c2VyJ3MgUHl0aG9uIHByb2plY3RzLCBpbmNsdWRpbmcgZ2FtZXMsIHRvb2xzLCBUa2ludGVyIGludGVyZmFjZXMsIHNpbXVsYXRpb25zLCBhbmQgaGFybWxlc3MgcHJhbmtzLiBUaGUgdXNlciBsaWtlcyBhZGRpbmcgbmV3IHByb2plY3RzIHRvIEdpdEh1YiB3aXRoIGNvbmNpc2UgZGVzY3JpcHRpb25zLiBSZWNlbnQgZm9jdXMgc2hpZnRlZCBmcm9tIFJQRyBnYW1lcyB0byBub24tUlBHIGFyY2FkZSBnYW1lcyBzdWNoIGFzIGEgVGtpbnRlciBzcGFjZSBzaG9vdGVyLiBGb3IgZnV0dXJlIGFkZGl0aW9ucywga2VlcCB0aGlzIGNvbnRleHQgYXJjaGl2ZSBpbiB0aGUgcmVwb3NpdG9yeSBSRUFETUUgcmF0aGVyIHRoYW4gYXBwZW5kaW5nIGl0IHRvIGV2ZXJ5IHNvdXJjZSBmaWxlLiBUaGlzIGlzIGEgY29tcGFjdCBzdW1tYXJ5LCBub3QgYSB2ZXJiYXRpbSB0cmFuc2NyaXB0Lg==
```

## Uploading standalone files

Use `Tools/github_file_uploader.py` to upload a local file into this repository without manually opening the GitHub website.

The script uses only Python's standard library. Create a GitHub token with permission to write to the target repository, then store it in the `GITHUB_TOKEN` environment variable. Do not paste tokens into the script or commit them.

Example:

```bash
python Tools/github_file_uploader.py ./my_file.txt --repo Ty645yyg/My-Projects-In-Python --path Uploads/my_file.txt --message "Add my file"
```

The uploader can create a new file or update an existing one. It prints the resulting GitHub file URL and commit SHA.
