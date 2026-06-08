"""
PDFPilot-CLI - Terminal User Interface
PDFPilot-CLI 终端用户界面

Interactive TUI for PDF operations using rich library (optional).
If rich is not installed, falls back to simple text output.
"""

import sys
import os
from typing import Optional, List, Dict, Any


class Colors:
    """ANSI color codes for terminal output."""
    RESET = "\033[0m"
    BOLD = "\033[1m"
    DIM = "\033[2m"
    RED = "\033[91m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    BLUE = "\033[94m"
    MAGENTA = "\033[95m"
    CYAN = "\033[96m"
    WHITE = "\033[97m"


class Banner:
    """PDFPilot ASCII banner."""

    TEXT = r"""
    ╔══════════════════════════════════════════════════════╗
    ║                                                      ║
    ║   🦞  PDFPilot-CLI                                   ║
    ║       Lightweight Terminal PDF Processing Engine     ║
    ║       轻量级终端 PDF 智能处理引擎                      ║
    ║                                                      ║
    ╚══════════════════════════════════════════════════════╝
    """

    @staticmethod
    def show():
        """Print the PDFPilot banner."""
        print(Colors.CYAN + Banner.TEXT + Colors.RESET)


def print_success(msg: str):
    """Print a success message."""
    print(f"  {Colors.GREEN}✓{Colors.RESET} {msg}")


def print_error(msg: str):
    """Print an error message."""
    print(f"  {Colors.RED}✗{Colors.RESET} {msg}")


def print_info(msg: str):
    """Print an info message."""
    print(f"  {Colors.BLUE}ℹ{Colors.RESET} {msg}")


def print_warning(msg: str):
    """Print a warning message."""
    print(f"  {Colors.YELLOW}⚠{Colors.RESET} {msg}")


def print_header(msg: str):
    """Print a section header."""
    print()
    print(f"  {Colors.BOLD}{Colors.MAGENTA}── {msg} ──{Colors.RESET}")
    print()


def print_result_table(data: Dict[str, Any]):
    """Print operation result as a formatted table."""
    if not data:
        return

    # Filter out internal fields for display
    skip_keys = {"status", "output_files_list", "results", "text_preview"}
    display_data = {k: v for k, v in data.items() if k not in skip_keys}

    max_key_len = max(len(str(k)) for k in display_data.keys()) if display_data else 0
    max_key_len = max(max_key_len, 20)

    for key, value in display_data.items():
        # Format key name for display
        display_key = key.replace("_", " ").title()
        if isinstance(value, dict):
            print(f"  {Colors.CYAN}{display_key:<{max_key_len}}{Colors.RESET}")
            for sub_key, sub_val in value.items():
                if sub_val is not None:
                    sub_display = str(sub_key).replace("_", " ").title()
                    print(f"    {Colors.DIM}{sub_display:<{max_key_len - 4}}{Colors.RESET} {sub_val}")
        elif value is not None:
            print(f"  {Colors.CYAN}{display_key:<{max_key_len}}{Colors.RESET} {value}")


def print_batch_summary(batch_result: Dict[str, Any]):
    """Print batch operation summary."""
    total = batch_result.get("total_files", 0)
    success = batch_result.get("successful", 0)
    failed = batch_result.get("failed", 0)

    print()
    print_header("Batch Operation Summary")

    print_success(f"Processed: {success}/{total} files")
    if failed > 0:
        print_warning(f"Failed: {failed} files")

    results = batch_result.get("results", [])
    for r in results:
        fname = os.path.basename(r.get("file", "unknown"))
        if r.get("status") == "success":
            print_success(f"  {fname}")
        else:
            print_error(f"  {fname}: {r.get('error', 'Unknown error')}")


def confirm_action(prompt: str) -> bool:
    """Ask user for confirmation (y/n)."""
    response = input(f"  {Colors.YELLOW}?{Colors.RESET} {prompt} [y/N]: ").strip().lower()
    return response in ("y", "yes")


def select_option(options: List[str], title: str = "Select an option") -> int:
    """Display options and get user selection."""
    print()
    print_header(title)
    for i, opt in enumerate(options, 1):
        print(f"  {Colors.CYAN}{i}.{Colors.RESET} {opt}")

    while True:
        try:
            choice = input(f"\n  {Colors.YELLOW}?{Colors.RESET} Enter choice [1-{len(options)}]: ").strip()
            idx = int(choice)
            if 1 <= idx <= len(options):
                return idx
        except (ValueError, EOFError):
            pass
        print_error(f"Please enter a number between 1 and {len(options)}")


def progress_message(msg: str):
    """Print a progress message."""
    print(f"  {Colors.DIM}⟳{Colors.RESET} {msg}...", end="\r")
    sys.stdout.flush()


def progress_done():
    """Clear progress message."""
    print(" " * 80, end="\r")
    sys.stdout.flush()
