"""
PDFPilot-CLI - Command Line Interface
PDFPilot-CLI 命令行接口

Main entry point for all PDF operations.
所有PDF操作的命令行入口。
"""

import sys
import argparse
import json
import os
from typing import List, Optional

from .engine import PDFEngine
from .tui import (
    Banner, print_success, print_error, print_info, print_warning,
    print_header, print_result_table, print_batch_summary, confirm_action,
    Colors,
)
from . import __version__


def create_parser() -> argparse.ArgumentParser:
    """Create the argument parser for PDFPilot-CLI."""
    parser = argparse.ArgumentParser(
        prog="pdfpilot",
        description="🦞 PDFPilot-CLI - Lightweight Terminal PDF Intelligent Processing Engine",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  pdfpilot merge file1.pdf file2.pdf -o merged.pdf
  pdfpilot split input.pdf --each-page -d ./output
  pdfpilot split input.pdf --ranges 1-3,5-7 -d ./output
  pdfpilot compress input.pdf -o compressed.pdf --quality high
  pdfpilot watermark input.pdf -o marked.pdf --text "CONFIDENTIAL"
  pdfpilot number input.pdf -o numbered.pdf --position bottom-center
  pdfpilot info input.pdf
  pdfpilot meta input.pdf -o output.pdf --title "My Doc" --author "Author"
  pdfpilot encrypt input.pdf -o encrypted.pdf --password "secret"
  pdfpilot decrypt encrypted.pdf -o decrypted.pdf --password "secret"
  pdfpilot extract-text input.pdf -o text.txt
  pdfpilot rotate input.pdf -o rotated.pdf --angle 90
  pdfpilot extract-pages input.pdf -o extracted.pdf --pages 1,3,5
  pdfpilot batch-compress *.pdf -d ./compressed --quality medium
  pdfpilot batch-watermark *.pdf -d ./watermarked --text "DRAFT"
  pdfpilot validate input.pdf
        """,
    )

    parser.add_argument(
        "-v", "--version",
        action="version",
        version=f"PDFPilot-CLI v{__version__}",
    )

    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # ─── merge ─────────────────────────────────────────────────
    merge_parser = subparsers.add_parser(
        "merge", help="Merge multiple PDF files into one",
        description="Merge multiple PDF files into a single document.",
    )
    merge_parser.add_argument("files", nargs="+", help="PDF files to merge")
    merge_parser.add_argument("-o", "--output", required=True, help="Output file path")
    merge_parser.add_argument("--no-bookmarks", action="store_true", help="Exclude bookmarks")
    merge_parser.add_argument("--no-outline", action="store_true", help="Exclude outline")

    # ─── split ─────────────────────────────────────────────────
    split_parser = subparsers.add_parser(
        "split", help="Split a PDF file by pages",
        description="Split a PDF file into multiple files by page ranges or individual pages.",
    )
    split_parser.add_argument("input", help="Input PDF file")
    split_parser.add_argument("-d", "--output-dir", required=True, help="Output directory")
    split_parser.add_argument("--each-page", action="store_true", help="Split into individual pages")
    split_parser.add_argument("--ranges", help="Page ranges (e.g., '1-3,5-7,10-12')")

    # ─── compress ──────────────────────────────────────────────
    compress_parser = subparsers.add_parser(
        "compress", help="Compress a PDF file",
        description="Reduce PDF file size by removing redundant data.",
    )
    compress_parser.add_argument("input", help="Input PDF file")
    compress_parser.add_argument("-o", "--output", required=True, help="Output file path")
    compress_parser.add_argument(
        "--quality", choices=["low", "medium", "high"], default="medium",
        help="Compression quality (default: medium)",
    )

    # ─── watermark ────────────────────────────────────────────
    watermark_parser = subparsers.add_parser(
        "watermark", help="Add watermark to a PDF",
        description="Add text watermark to all pages of a PDF file.",
    )
    watermark_parser.add_argument("input", help="Input PDF file")
    watermark_parser.add_argument("-o", "--output", required=True, help="Output file path")
    watermark_parser.add_argument("--text", required=True, help="Watermark text")
    watermark_parser.add_argument("--opacity", type=float, default=0.3, help="Opacity (0.0-1.0, default: 0.3)")
    watermark_parser.add_argument("--font-size", type=int, default=36, help="Font size (default: 36)")
    watermark_parser.add_argument("--angle", type=int, default=45, help="Rotation angle (default: 45)")
    watermark_parser.add_argument(
        "--layer", choices=["background", "foreground"], default="background",
        help="Watermark layer (default: background)",
    )

    # ─── number (page numbers) ─────────────────────────────────
    number_parser = subparsers.add_parser(
        "number", help="Add page numbers to a PDF",
        description="Add page numbers to all pages of a PDF file.",
    )
    number_parser.add_argument("input", help="Input PDF file")
    number_parser.add_argument("-o", "--output", required=True, help="Output file path")
    number_parser.add_argument(
        "--position", choices=["bottom-center", "bottom-left", "bottom-right",
                                "top-center", "top-left", "top-right"],
        default="bottom-center", help="Page number position",
    )
    number_parser.add_argument("--start", type=int, default=1, help="Starting page number")
    number_parser.add_argument("--font-size", type=int, default=12, help="Font size")
    number_parser.add_argument("--format", default="{page}/{total}", help="Format template")

    # ─── info ─────────────────────────────────────────────────
    info_parser = subparsers.add_parser(
        "info", help="Get PDF metadata and info",
        description="Display metadata and information about a PDF file.",
    )
    info_parser.add_argument("input", help="Input PDF file")
    info_parser.add_argument("--json", action="store_true", help="Output as JSON")

    # ─── meta (set metadata) ──────────────────────────────────
    meta_parser = subparsers.add_parser(
        "meta", help="Set PDF metadata",
        description="Edit metadata of a PDF file.",
    )
    meta_parser.add_argument("input", help="Input PDF file")
    meta_parser.add_argument("-o", "--output", required=True, help="Output file path")
    meta_parser.add_argument("--title", help="Document title")
    meta_parser.add_argument("--author", help="Document author")
    meta_parser.add_argument("--subject", help="Document subject")
    meta_parser.add_argument("--creator", help="Document creator")
    meta_parser.add_argument("--keywords", help="Keywords")

    # ─── encrypt ───────────────────────────────────────────────
    encrypt_parser = subparsers.add_parser(
        "encrypt", help="Encrypt a PDF file",
        description="Add password protection to a PDF file.",
    )
    encrypt_parser.add_argument("input", help="Input PDF file")
    encrypt_parser.add_argument("-o", "--output", required=True, help="Output file path")
    encrypt_parser.add_argument("--password", required=True, help="User password")
    encrypt_parser.add_argument("--owner-password", help="Owner password (optional)")

    # ─── decrypt ───────────────────────────────────────────────
    decrypt_parser = subparsers.add_parser(
        "decrypt", help="Decrypt a PDF file",
        description="Remove password protection from a PDF file.",
    )
    decrypt_parser.add_argument("input", help="Input PDF file")
    decrypt_parser.add_argument("-o", "--output", required=True, help="Output file path")
    decrypt_parser.add_argument("--password", required=True, help="Password to decrypt")

    # ─── extract-text ──────────────────────────────────────────
    extract_text_parser = subparsers.add_parser(
        "extract-text", help="Extract text from a PDF",
        description="Extract text content from a PDF file.",
    )
    extract_text_parser.add_argument("input", help="Input PDF file")
    extract_text_parser.add_argument("-o", "--output", help="Output text file path")
    extract_text_parser.add_argument("--pages", help="Specific pages (e.g., '1,3,5')")

    # ─── rotate ───────────────────────────────────────────────
    rotate_parser = subparsers.add_parser(
        "rotate", help="Rotate PDF pages",
        description="Rotate pages in a PDF file.",
    )
    rotate_parser.add_argument("input", help="Input PDF file")
    rotate_parser.add_argument("-o", "--output", required=True, help="Output file path")
    rotate_parser.add_argument(
        "--angle", type=int, choices=[90, 180, 270], default=90,
        help="Rotation angle (default: 90)",
    )
    rotate_parser.add_argument("--pages", help="Specific pages to rotate (e.g., '1,3,5')")

    # ─── extract-pages ────────────────────────────────────────
    extract_pages_parser = subparsers.add_parser(
        "extract-pages", help="Extract specific pages from a PDF",
        description="Extract specific pages into a new PDF file.",
    )
    extract_pages_parser.add_argument("input", help="Input PDF file")
    extract_pages_parser.add_argument("-o", "--output", required=True, help="Output file path")
    extract_pages_parser.add_argument("--pages", required=True, help="Pages to extract (e.g., '1,3,5-7')")

    # ─── batch-compress ──────────────────────────────────────
    batch_compress_parser = subparsers.add_parser(
        "batch-compress", help="Batch compress multiple PDFs",
        description="Compress multiple PDF files at once.",
    )
    batch_compress_parser.add_argument("files", nargs="+", help="PDF files to compress")
    batch_compress_parser.add_argument("-d", "--output-dir", required=True, help="Output directory")
    batch_compress_parser.add_argument(
        "--quality", choices=["low", "medium", "high"], default="medium",
        help="Compression quality",
    )

    # ─── batch-watermark ─────────────────────────────────────
    batch_watermark_parser = subparsers.add_parser(
        "batch-watermark", help="Batch add watermark to PDFs",
        description="Add watermark to multiple PDF files at once.",
    )
    batch_watermark_parser.add_argument("files", nargs="+", help="PDF files")
    batch_watermark_parser.add_argument("-d", "--output-dir", required=True, help="Output directory")
    batch_watermark_parser.add_argument("--text", required=True, help="Watermark text")
    batch_watermark_parser.add_argument("--opacity", type=float, default=0.3, help="Opacity")

    # ─── validate ─────────────────────────────────────────────
    validate_parser = subparsers.add_parser(
        "validate", help="Validate a PDF file",
        description="Check if a file is a valid PDF.",
    )
    validate_parser.add_argument("input", help="Input PDF file")
    validate_parser.add_argument("--json", action="store_true", help="Output as JSON")

    return parser


def execute_command(args: argparse.Namespace) -> int:
    """Execute the PDFPilot command. Returns exit code."""
    engine = PDFEngine()
    command = args.command

    if not command:
        Banner.show()
        print_info("Run 'pdfpilot --help' to see available commands.")
        return 0

    try:
        # ─── merge ─────────────────────────────────────────────
        if command == "merge":
            print_header("Merging PDF Files")
            result = engine.merge_files(
                file_paths=args.files,
                output_path=args.output,
                bookmarks=not args.no_bookmarks,
                outline=not args.no_outline,
            )
            print_success(f"Merged {result['files_merged']} files → {args.output}")
            print_result_table(result)

        # ─── split ─────────────────────────────────────────────
        elif command == "split":
            print_header("Splitting PDF File")
            result = engine.split_file(
                input_path=args.input,
                output_dir=args.output_dir,
                ranges=args.ranges.split(",") if args.ranges else None,
                each_page=args.each_page,
            )
            print_success(f"Split into {result['output_files']} files → {args.output_dir}")
            print_result_table(result)

        # ─── compress ──────────────────────────────────────────
        elif command == "compress":
            print_header("Compressing PDF File")
            result = engine.compress_file(
                input_path=args.input,
                output_path=args.output,
                quality=args.quality,
            )
            print_success(f"Compressed: {result['original_size_human']} → {result['compressed_size_human']}")
            print_info(f"Size reduction: {result['reduction_percent']}%")
            print_result_table(result)

        # ─── watermark ────────────────────────────────────────
        elif command == "watermark":
            print_header("Adding Watermark")
            result = engine.add_watermark(
                input_path=args.input,
                output_path=args.output,
                text=args.text,
                opacity=args.opacity,
                font_size=args.font_size,
                angle=args.angle,
                layer=args.layer,
            )
            print_success(f"Watermark added to {result['pages_watermarked']} pages")
            print_result_table(result)

        # ─── number ────────────────────────────────────────────
        elif command == "number":
            print_header("Adding Page Numbers")
            result = engine.add_page_numbers(
                input_path=args.input,
                output_path=args.output,
                position=args.position,
                start_number=args.start,
                font_size=args.font_size,
                format_template=args.format,
            )
            print_success(f"Page numbers added to {result['pages_numbered']} pages")
            print_result_table(result)

        # ─── info ──────────────────────────────────────────────
        elif command == "info":
            print_header("PDF Information")
            result = engine.get_metadata(input_path=args.input)
            if args.json:
                print(json.dumps(result, indent=2, ensure_ascii=False))
            else:
                print_result_table(result)

        # ─── meta ──────────────────────────────────────────────
        elif command == "meta":
            print_header("Setting PDF Metadata")
            result = engine.set_metadata(
                input_path=args.input,
                output_path=args.output,
                title=args.title,
                author=args.author,
                subject=args.subject,
                creator=args.creator,
                keywords=args.keywords,
            )
            print_success(f"Metadata updated → {args.output}")
            print_result_table(result)

        # ─── encrypt ───────────────────────────────────────────
        elif command == "encrypt":
            print_header("Encrypting PDF File")
            result = engine.encrypt_file(
                input_path=args.input,
                output_path=args.output,
                password=args.password,
                owner_password=args.owner_password,
            )
            print_success(f"PDF encrypted → {args.output}")
            print_result_table(result)

        # ─── decrypt ───────────────────────────────────────────
        elif command == "decrypt":
            print_header("Decrypting PDF File")
            result = engine.decrypt_file(
                input_path=args.input,
                output_path=args.output,
                password=args.password,
            )
            print_success(f"PDF decrypted → {args.output}")
            print_result_table(result)

        # ─── extract-text ─────────────────────────────────────
        elif command == "extract-text":
            print_header("Extracting Text")
            pages = None
            if args.pages:
                pages = [int(p.strip()) for p in args.pages.split(",")]
            result = engine.extract_text(
                input_path=args.input,
                output_path=args.output,
                pages=pages,
            )
            print_success(f"Extracted text from {result['pages_extracted']} pages")
            if args.output:
                print_info(f"Text saved to: {args.output}")
            print_result_table(result)

        # ─── rotate ───────────────────────────────────────────
        elif command == "rotate":
            print_header("Rotating PDF Pages")
            pages = None
            if args.pages:
                pages = [int(p.strip()) for p in args.pages.split(",")]
            result = engine.rotate_pages(
                input_path=args.input,
                output_path=args.output,
                angle=args.angle,
                pages=pages,
            )
            print_success(f"Rotated {result['pages_rotated']} pages by {args.angle}°")
            print_result_table(result)

        # ─── extract-pages ──────────────────────────────────
        elif command == "extract-pages":
            print_header("Extracting Pages")
            pages = PDFEngine._parse_page_range(args.pages, 99999)
            result = engine.extract_pages(
                input_path=args.input,
                output_path=args.output,
                pages=pages,
            )
            print_success(f"Extracted {result['pages_extracted']} pages → {args.output}")
            print_result_table(result)

        # ─── batch-compress ──────────────────────────────────
        elif command == "batch-compress":
            print_header("Batch Compressing PDF Files")
            result = engine.batch_compress(
                file_paths=args.files,
                output_dir=args.output_dir,
                quality=args.quality,
            )
            print_batch_summary(result)

        # ─── batch-watermark ─────────────────────────────────
        elif command == "batch-watermark":
            print_header("Batch Adding Watermarks")
            result = engine.batch_watermark(
                file_paths=args.files,
                output_dir=args.output_dir,
                text=args.text,
                opacity=args.opacity,
            )
            print_batch_summary(result)

        # ─── validate ─────────────────────────────────────────
        elif command == "validate":
            result = PDFEngine.validate_pdf(input_path=args.input)
            if args.json:
                print(json.dumps(result, indent=2, ensure_ascii=False))
            else:
                if result["valid"]:
                    print_success(f"Valid PDF: {result['pages']} pages")
                    if result.get("encrypted"):
                        print_warning("PDF is encrypted")
                else:
                    print_error(f"Invalid PDF: {result.get('error', 'Unknown error')}")

        return 0

    except FileNotFoundError as e:
        print_error(str(e))
        return 1
    except ValueError as e:
        print_error(str(e))
        return 1
    except PermissionError as e:
        print_error(f"Permission denied: {e}")
        return 1
    except Exception as e:
        print_error(f"Unexpected error: {e}")
        return 1


def main():
    """Main entry point for PDFPilot-CLI."""
    parser = create_parser()
    args = parser.parse_args()
    sys.exit(execute_command(args))


if __name__ == "__main__":
    main()
