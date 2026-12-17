# Third-party prompt licenses

Most prompts in `content/prompts/` come from the open-source collections below.
Every imported file records its `source`, `source_url`, `license` and `author`
in its frontmatter, and the prompt page shows them.

| Source | Prompts | License |
|---|---|---|
| [Fabric](https://github.com/danielmiessler/fabric) (`data/patterns`) | 264 | MIT |
| [GitHub awesome-copilot](https://github.com/github/awesome-copilot) (`agents/`) | 225 | MIT |
| [prompts.chat / awesome-chatgpt-prompts](https://github.com/f/awesome-chatgpt-prompts) (`prompts.csv`) | 507 | CC0 1.0 (public domain) |

Changes made on import: Fabric prompts get an `{{input}}` placeholder appended;
prompts.chat `${var}` placeholders are converted to `{{var}}`; upstream
frontmatter is replaced with this library's format. Prompt text is otherwise unchanged.

---

## Fabric — MIT License

MIT License

Copyright (c) 2012-2024 Scott Chacon and others

Permission is hereby granted, free of charge, to any person obtaining
a copy of this software and associated documentation files (the
"Software"), to deal in the Software without restriction, including
without limitation the rights to use, copy, modify, merge, publish,
distribute, sublicense, and/or sell copies of the Software, and to
permit persons to whom the Software is furnished to do so, subject to
the following conditions:

The above copyright notice and this permission notice shall be
included in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,
EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF
MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND
NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE
LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION
OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION
WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.
---

## GitHub awesome-copilot — MIT License

MIT License

Copyright GitHub, Inc.

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
---

## prompts.chat — CC0 1.0 Universal

Prompt content (prompts.csv) is dedicated to the public domain under CC0 1.0: https://creativecommons.org/publicdomain/zero/1.0/
