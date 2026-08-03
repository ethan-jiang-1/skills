#!/usr/bin/env python3
"""Convert one Markdown directory into a sibling PDF mirror."""

from __future__ import annotations

import argparse
import os
from pathlib import Path
import shutil
import signal
import subprocess
import sys
import tempfile
import time
import uuid


MARKDOWN_SUFFIXES = {".md", ".markdown"}
IGNORED_DIRECTORIES = {".git", "node_modules", ".venv", "__pycache__"}
MACOS_BROWSERS = (
    Path("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"),
    Path("/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge"),
)
BROWSER_COMMANDS = (
    "google-chrome",
    "google-chrome-stable",
    "chromium",
    "chromium-browser",
    "microsoft-edge",
    "msedge",
)


class ConversionError(Exception):
    """Stop a conversion without publishing the staging directory."""


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Convert a Markdown directory into a sibling PDF mirror."
    )
    parser.add_argument("source", type=Path, help="Directory containing Markdown files")
    parser.add_argument(
        "--replace",
        action="store_true",
        help="Replace an existing sibling <source>_PDF directory after success",
    )
    parser.add_argument(
        "--browser",
        help="Chrome, Chromium, or Edge executable to use instead of auto-discovery",
    )
    parser.add_argument(
        "--css",
        action="append",
        default=[],
        type=Path,
        metavar="PATH",
        help="Append a stylesheet after the bundled PDF stylesheet",
    )
    parser.add_argument(
        "--timeout",
        type=float,
        default=90,
        metavar="SECONDS",
        help="Maximum rendering time for each PDF (default: 90)",
    )
    return parser.parse_args()


def path_exists(path: Path) -> bool:
    return path.exists() or path.is_symlink()


def require_executable(name: str) -> str:
    executable = shutil.which(name)
    if executable:
        return executable
    raise ConversionError(f"Required executable not found on PATH: {name}")


def resolve_browser(value: str | None) -> Path:
    if value:
        supplied = Path(value).expanduser()
        if supplied.is_file() and os.access(supplied, os.X_OK):
            return supplied.resolve()
        discovered = shutil.which(value)
        if discovered:
            return Path(discovered).resolve()
        raise ConversionError(f"Browser executable was not found: {value}")

    for candidate in MACOS_BROWSERS:
        if candidate.is_file() and os.access(candidate, os.X_OK):
            return candidate

    for command in BROWSER_COMMANDS:
        discovered = shutil.which(command)
        if discovered:
            return Path(discovered).resolve()

    raise ConversionError(
        "No Chrome, Chromium, or Edge executable was found. "
        "Install one or pass --browser <path>."
    )


def collect_markdown_files(source: Path) -> list[Path]:
    files: list[Path] = []
    for current, directories, filenames in os.walk(source):
        directories[:] = sorted(
            name for name in directories if name not in IGNORED_DIRECTORIES
        )
        current_path = Path(current)
        for filename in sorted(filenames):
            candidate = current_path / filename
            if candidate.suffix.lower() in MARKDOWN_SUFFIXES and candidate.is_file():
                files.append(candidate)
    return files


def relative_pdf_path(source_root: Path, markdown_file: Path) -> Path:
    return markdown_file.relative_to(source_root).with_suffix(".pdf")


def assert_unique_targets(source_root: Path, markdown_files: list[Path]) -> None:
    targets: dict[str, Path] = {}
    for markdown_file in markdown_files:
        target = relative_pdf_path(source_root, markdown_file)
        key = str(target).casefold()
        previous = targets.get(key)
        if previous:
            raise ConversionError(
                "Two source files map to the same PDF on a case-insensitive "
                f"filesystem: {previous.relative_to(source_root)} and "
                f"{markdown_file.relative_to(source_root)}"
            )
        targets[key] = markdown_file


def run_pandoc(
    pandoc: str,
    markdown_file: Path,
    source_root: Path,
    html_output: Path,
    default_css: Path,
    extra_css: list[Path],
    link_filter: Path,
) -> None:
    resource_path = os.pathsep.join(
        (str(markdown_file.parent), str(source_root))
    )
    command = [
        pandoc,
        str(markdown_file),
        "--standalone",
        "--embed-resources",
        "--fail-if-warnings",
        "--metadata",
        f"title={markdown_file.stem}",
        "--resource-path",
        resource_path,
        "--css",
        str(default_css),
        "--lua-filter",
        str(link_filter),
        "--output",
        str(html_output),
    ]
    for stylesheet in extra_css:
        command.extend(("--css", str(stylesheet)))

    result = subprocess.run(command, capture_output=True, text=True)
    if result.returncode:
        details = result.stderr.strip() or result.stdout.strip() or "unknown Pandoc error"
        raise ConversionError(details)


def is_valid_pdf(path: Path) -> bool:
    if not path.is_file() or path.stat().st_size < 1024:
        return False
    with path.open("rb") as pdf_file:
        return pdf_file.read(5) == b"%PDF-"


def stop_process_group(process: subprocess.Popen[object]) -> None:
    if process.poll() is not None:
        return
    try:
        os.killpg(process.pid, signal.SIGTERM)
    except ProcessLookupError:
        return
    try:
        process.wait(timeout=3)
    except subprocess.TimeoutExpired:
        try:
            os.killpg(process.pid, signal.SIGKILL)
        except ProcessLookupError:
            return
        process.wait()


def render_html(
    browser: Path,
    html_input: Path,
    pdf_output: Path,
    workspace: Path,
    timeout: float,
) -> None:
    profile = workspace / "browser-profile"
    command = [
        str(browser),
        "--headless=new",
        "--disable-gpu",
        "--disable-javascript",
        "--disable-background-networking",
        "--disable-component-update",
        "--disable-default-apps",
        "--disable-extensions",
        "--disable-sync",
        "--metrics-recording-only",
        "--no-default-browser-check",
        "--no-first-run",
        "--no-pings",
        "--no-pdf-header-footer",
        f"--user-data-dir={profile}",
        f"--print-to-pdf={pdf_output}",
        html_input.as_uri(),
    ]
    process = subprocess.Popen(
        command,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        start_new_session=True,
    )
    deadline = time.monotonic() + timeout
    last_size: int | None = None
    stable_since: float | None = None
    ready = False

    try:
        while time.monotonic() < deadline:
            if is_valid_pdf(pdf_output):
                current_size = pdf_output.stat().st_size
                if current_size == last_size:
                    stable_since = stable_since or time.monotonic()
                    if time.monotonic() - stable_since >= 1:
                        ready = True
                        break
                else:
                    last_size = current_size
                    stable_since = None
            if process.poll() is not None and not is_valid_pdf(pdf_output):
                raise ConversionError(
                    f"Browser exited with status {process.returncode} before creating a valid PDF"
                )
            time.sleep(0.2)
    finally:
        stop_process_group(process)

    if not ready or not is_valid_pdf(pdf_output):
        raise ConversionError(f"Browser did not create a valid PDF within {timeout:g} seconds")


def convert_one(
    pandoc: str,
    browser: Path,
    markdown_file: Path,
    source_root: Path,
    output_file: Path,
    default_css: Path,
    extra_css: list[Path],
    link_filter: Path,
    timeout: float,
) -> None:
    output_file.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="markdown-directory-to-pdf-") as temp_name:
        workspace = Path(temp_name)
        html_output = workspace / "document.html"
        pdf_output = workspace / "document.pdf"
        run_pandoc(
            pandoc,
            markdown_file,
            source_root,
            html_output,
            default_css,
            extra_css,
            link_filter,
        )
        render_html(browser, html_output, pdf_output, workspace, timeout)
        shutil.copy2(pdf_output, output_file)


def publish(staging: Path, destination: Path, replace: bool) -> None:
    if not path_exists(destination):
        staging.rename(destination)
        return

    if not replace:
        raise ConversionError(f"Destination already exists: {destination}")
    if not destination.is_dir() or destination.is_symlink():
        raise ConversionError(
            f"Refusing to replace a non-directory destination: {destination}"
        )

    backup = destination.with_name(
        f".{destination.name}.previous-{uuid.uuid4().hex}"
    )
    destination.rename(backup)
    try:
        staging.rename(destination)
    except Exception:
        backup.rename(destination)
        raise
    shutil.rmtree(backup)


def main() -> int:
    args = parse_args()
    if args.timeout <= 0:
        print("Error: --timeout must be greater than zero.", file=sys.stderr)
        return 2

    source = args.source.expanduser().resolve()
    if not source.is_dir():
        print(f"Error: source directory not found: {source}", file=sys.stderr)
        return 2

    destination = source.with_name(f"{source.name}_PDF")
    if path_exists(destination) and not args.replace:
        print(
            f"Error: destination already exists: {destination}\n"
            "Re-run with --replace only after the existing output is approved for replacement.",
            file=sys.stderr,
        )
        return 2
    if path_exists(destination) and (
        not destination.is_dir() or destination.is_symlink()
    ):
        print(
            f"Error: destination is not a replaceable directory: {destination}",
            file=sys.stderr,
        )
        return 2

    skill_dir = Path(__file__).resolve().parents[1]
    default_css = skill_dir / "assets" / "markdown-to-pdf.css"
    link_filter = skill_dir / "scripts" / "rewrite_markdown_links.lua"
    try:
        pandoc = require_executable("pandoc")
        browser = resolve_browser(args.browser)
        for required_path in (default_css, link_filter):
            if not required_path.is_file():
                raise ConversionError(f"Bundled resource not found: {required_path}")
        extra_css = [stylesheet.expanduser().resolve() for stylesheet in args.css]
        for stylesheet in extra_css:
            if not stylesheet.is_file():
                raise ConversionError(f"Stylesheet not found: {stylesheet}")
        markdown_files = collect_markdown_files(source)
        if not markdown_files:
            raise ConversionError(f"No Markdown files found below: {source}")
        assert_unique_targets(source, markdown_files)
    except ConversionError as error:
        print(f"Error: {error}", file=sys.stderr)
        return 2

    staging: Path | None = Path(
        tempfile.mkdtemp(prefix=f".{source.name}_PDF-staging-", dir=source.parent)
    )
    failures: list[tuple[Path, str]] = []
    try:
        for index, markdown_file in enumerate(markdown_files, start=1):
            relative_source = markdown_file.relative_to(source)
            relative_pdf = relative_pdf_path(source, markdown_file)
            print(f"[{index}/{len(markdown_files)}] {relative_source} -> {relative_pdf}")
            try:
                convert_one(
                    pandoc,
                    browser,
                    markdown_file,
                    source,
                    staging / relative_pdf,
                    default_css,
                    extra_css,
                    link_filter,
                    args.timeout,
                )
            except ConversionError as error:
                failures.append((relative_source, str(error)))

        if failures:
            print("\nConversion failed; no PDF mirror was published:", file=sys.stderr)
            for relative_source, message in failures:
                print(f"- {relative_source}: {message}", file=sys.stderr)
            return 1

        output_count = len(list(staging.rglob("*.pdf")))
        if output_count != len(markdown_files):
            raise ConversionError(
                f"Expected {len(markdown_files)} PDFs in staging, found {output_count}"
            )
        publish(staging, destination, args.replace)
        staging = None
        print(
            f"Created PDF mirror: {destination}\n"
            f"Converted {len(markdown_files)} Markdown files to {output_count} PDFs."
        )
        return 0
    except ConversionError as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1
    finally:
        if staging is not None and staging.exists():
            shutil.rmtree(staging)


if __name__ == "__main__":
    raise SystemExit(main())
