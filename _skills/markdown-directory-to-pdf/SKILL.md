---
name: markdown-directory-to-pdf
description: Convert a Markdown directory into a sibling PDF mirror.
---

# Markdown Directory To Pdf

Create a PDF mirror: every `.md` or `.markdown` file beneath a source directory becomes a same-relative-path `.pdf` in `<source-directory>_PDF`.

Use [the converter](./scripts/convert_markdown_directory.py) instead of assembling a one-off Pandoc command. It embeds local resources before printing, rewrites local Markdown links to PDF links, validates each PDF, and publishes only a complete mirror.

## Convert

1. Resolve the source directory from the user's request. Convert only that directory; do not infer a broad parent directory.
2. Check the derived destination: `<source-directory>_PDF`, beside the source directory.
3. Run:

   ```bash
   python3 <skill-dir>/scripts/convert_markdown_directory.py <source-directory>
   ```

4. When the destination already exists, present it to the user. Re-run only after the user authorizes replacement:

   ```bash
   python3 <skill-dir>/scripts/convert_markdown_directory.py <source-directory> --replace
   ```

5. Report the destination and source/PDF count. Completion requires one valid PDF for every eligible Markdown source and no conversion failure.

## Rendering Contract

- Require `pandoc` and a Chromium browser on macOS. The converter finds Google Chrome or Microsoft Edge; use `--browser <path>` when discovery is wrong.
- Preserve the source tree below the destination. `guides/intro.md` becomes `guides/intro.pdf`.
- Exclude `.git`, `node_modules`, `.venv`, and `__pycache__` from enumeration.
- Keep the source directory unchanged. Build in a temporary sibling directory; replace the destination only after every conversion succeeds.
- Treat missing embedded resources, output collisions, invalid PDF headers, browser timeouts, and Pandoc warnings as failures. Report the failing relative Markdown path; do not publish a partial mirror.
- Pass `--css <path>` to append a custom stylesheet after the bundled A4 stylesheet.

## Repair a Failed Run

Read the reported failure before changing source files. Missing image warnings usually mean the Markdown link is wrong or points outside the material the user intended to convert. If the browser is absent, install or select an existing Chrome/Chromium/Edge executable that can produce an unwatermarked PDF.
