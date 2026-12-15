# -*- coding: utf-8 -*-
"""Builds en/index.html (the English home page) from index.html.

The home page holds both languages; the URL decides which one shows.
After ANY change to index.html, run from the repo root:  python _tools/build_en.py
"""
import os, sys

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
s = open(os.path.join(root, "index.html"), encoding="utf-8").read()

def rep(old, new):
    global s
    if s.count(old) != 1:
        sys.exit("build_en: expected exactly one match for: " + old[:90])
    s = s.replace(old, new)

rep('<html lang="es">', '<html lang="en">')
start = s.index("<title>"); end = s.index("</title>") + len("</title>")
s = s[:start] + "<title>AI Automation, CRM and WhatsApp Assistants in Guayaquil, Ecuador | Agencia Blu</title>" + s[end:]
start = s.index('<meta name="description" content="'); end = s.index(">", start) + 1
s = s[:start] + '<meta name="description" content="WhatsApp AI assistants, CRMs, client portals and AI training for companies. We automate your back office from Guayaquil, for Ecuador, the US and the Gulf.">' + s[end:]
start = s.index('<meta property="og:title" content="'); end = s.index(">", start) + 1
s = s[:start] + '<meta property="og:title" content="Agencia Blu · AI automation, CRM and WhatsApp assistants">' + s[end:]
start = s.index('<meta property="og:description" content="'); end = s.index(">", start) + 1
s = s[:start] + '<meta property="og:description" content="Operations, CRM and artificial intelligence for companies that want to grow.">' + s[end:]
rep('<meta property="og:url" content="https://agenciablu.com/">', '<meta property="og:url" content="https://agenciablu.com/en/">')
rep('<meta property="og:locale" content="es_EC"><meta property="og:locale:alternate" content="en_US">',
    '<meta property="og:locale" content="en_US"><meta property="og:locale:alternate" content="es_EC">')
rep('<link rel="canonical" href="https://agenciablu.com/">', '<link rel="canonical" href="https://agenciablu.com/en/">')
rep('<button id="btn-es" aria-pressed="true"', '<button id="btn-es" aria-pressed="false"')
rep('<button id="btn-en" aria-pressed="false"', '<button id="btn-en" aria-pressed="true"')

os.makedirs(os.path.join(root, "en"), exist_ok=True)
open(os.path.join(root, "en", "index.html"), "w", encoding="utf-8").write(s)
print("wrote en/index.html")
