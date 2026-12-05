#!/usr/bin/env python3
"""Rebuild the certificate gallery in README.md from the files in /certificate.

Images become a 3-column grid; PDFs are listed as links. The gallery lives between
<!--CERTS:START--> and <!--CERTS:END--> in README.md, so nothing else is touched.
File names become captions: "Fortinet_NSE3.png" -> "Fortinet NSE3".
"""
import os, re
from urllib.parse import quote

ROOT = os.path.join(os.path.dirname(__file__), "..")
CERT_DIR = os.path.join(ROOT, "certificate")
README = os.path.join(ROOT, "README.md")
IMG = {".png", ".jpg", ".jpeg", ".webp", ".gif"}

def caption(path):
    name = os.path.splitext(os.path.basename(path))[0]
    return re.sub(r"[_\-]+", " ", name).strip()

def build():
    if not os.path.isdir(CERT_DIR):
        return "_Add your certificate files to the `certificate/` folder and this gallery fills itself._"
    imgs, pdfs = [], []
    for base, _, files in os.walk(CERT_DIR):
        for f in sorted(files):
            rel = os.path.relpath(os.path.join(base, f), ROOT).replace(os.sep, "/")
            ext = os.path.splitext(f)[1].lower()
            (imgs if ext in IMG else pdfs if ext == ".pdf" else []).append(rel)
    out = []
    if imgs:
        out.append("<table>")
        for i in range(0, len(imgs), 3):
            out.append("<tr>")
            for rel in imgs[i:i + 3]:
                url = quote(rel)
                out.append(f'<td align="center" width="33%"><a href="{url}"><img src="{url}" width="260" alt="{caption(rel)}"></a><br><sub>{caption(rel)}</sub></td>')
            out.append("</tr>")
        out.append("</table>")
    if pdfs:
        out.append("")
        out.extend(f"- [{caption(p)}]({quote(p)})" for p in pdfs)
    return "\n".join(out) or "_The `certificate/` folder is empty._"

def main():
    text = open(README, encoding="utf-8").read()
    new = re.sub(r"(<!--CERTS:START-->).*?(<!--CERTS:END-->)", lambda m: f"{m.group(1)}\n{build()}\n{m.group(2)}", text, flags=re.S)
    if new != text:
        open(README, "w", encoding="utf-8").write(new)
        print("gallery updated")

if __name__ == "__main__":
    main()
