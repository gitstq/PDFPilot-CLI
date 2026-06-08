"""
PDFPilot-CLI - Core PDF Processing Engine
PDFPilot-CLI 核心 PDF 处理引擎

All PDF operations are implemented using pypdf library.
所有 PDF 操作均基于 pypdf 库实现。
"""

import os
import io
import copy
from typing import List, Optional, Tuple, Dict, Any
from pathlib import Path

from pypdf import PdfReader, PdfWriter
from pypdf.generic import NameObject, DecodedStreamObject


class PDFEngine:
    """Core PDF processing engine. 核心PDF处理引擎"""

    def __init__(self):
        self._reader: Optional[PdfReader] = None
        self._writer: Optional[PdfWriter] = None

    # ─── Merge Operations 合并操作 ───────────────────────────────

    def merge_files(
        self,
        file_paths: List[str],
        output_path: str,
        bookmarks: bool = True,
        outline: bool = True,
    ) -> Dict[str, Any]:
        """
        Merge multiple PDF files into one.
        将多个PDF文件合并为一个文件。

        Args:
            file_paths: List of PDF file paths to merge
            output_path: Output file path
            bookmarks: Whether to include bookmarks from source files
            outline: Whether to include outline

        Returns:
            Dict with operation result info
        """
        if not file_paths:
            raise ValueError("No PDF files provided for merging")

        # Validate all input files
        for fp in file_paths:
            if not os.path.isfile(fp):
                raise FileNotFoundError(f"PDF file not found: {fp}")
            if not fp.lower().endswith('.pdf'):
                raise ValueError(f"Not a PDF file: {fp}")

        writer = PdfWriter()

        for i, fp in enumerate(file_paths):
            reader = PdfReader(fp)
            for page in reader.pages:
                writer.add_page(page)

        with open(output_path, "wb") as f:
            writer.write(f)

        # Gather output info
        output_size = os.path.getsize(output_path)
        output_reader = PdfReader(output_path)
        total_pages = len(output_reader.pages)

        return {
            "status": "success",
            "output_path": output_path,
            "total_pages": total_pages,
            "files_merged": len(file_paths),
            "output_size_bytes": output_size,
            "output_size_human": self._format_size(output_size),
        }

    # ─── Split Operations 拆分操作 ───────────────────────────────

    def split_file(
        self,
        input_path: str,
        output_dir: str,
        ranges: Optional[List[str]] = None,
        each_page: bool = False,
    ) -> Dict[str, Any]:
        """
        Split a PDF file by page ranges or into individual pages.
        按页码范围拆分PDF文件，或拆分为单页文件。

        Args:
            input_path: Input PDF file path
            output_dir: Output directory for split files
            ranges: Page ranges like ["1-3", "5-7", "10-12"]
            each_page: If True, split every page into separate files

        Returns:
            Dict with operation result info
        """
        if not os.path.isfile(input_path):
            raise FileNotFoundError(f"PDF file not found: {input_path}")

        os.makedirs(output_dir, exist_ok=True)

        reader = PdfReader(input_path)
        total_pages = len(reader.pages)
        base_name = Path(input_path).stem
        output_files = []

        if each_page:
            # Split each page individually
            for i in range(total_pages):
                writer = PdfWriter()
                writer.add_page(reader.pages[i])
                out_file = os.path.join(output_dir, f"{base_name}_page_{i + 1}.pdf")
                with open(out_file, "wb") as f:
                    writer.write(f)
                output_files.append(out_file)
        elif ranges:
            # Split by specified ranges
            for range_str in ranges:
                pages = self._parse_page_range(range_str, total_pages)
                writer = PdfWriter()
                for page_num in pages:
                    writer.add_page(reader.pages[page_num - 1])
                safe_range = range_str.replace(" ", "").replace(",", "-")
                out_file = os.path.join(output_dir, f"{base_name}_pages_{safe_range}.pdf")
                with open(out_file, "wb") as f:
                    writer.write(f)
                output_files.append(out_file)
        else:
            raise ValueError("Must specify either 'ranges' or 'each_page=True'")

        return {
            "status": "success",
            "input_pages": total_pages,
            "output_files": len(output_files),
            "output_dir": output_dir,
            "output_files_list": output_files,
        }

    # ─── Compress Operations 压缩操作 ────────────────────────────

    def compress_file(
        self,
        input_path: str,
        output_path: str,
        quality: str = "medium",
    ) -> Dict[str, Any]:
        """
        Compress a PDF file by removing redundant data.
        通过移除冗余数据压缩PDF文件。

        Args:
            input_path: Input PDF file path
            output_path: Output file path
            quality: Compression quality (low, medium, high)

        Returns:
            Dict with compression result info
        """
        if not os.path.isfile(input_path):
            raise FileNotFoundError(f"PDF file not found: {input_path}")

        reader = PdfReader(input_path)
        writer = PdfWriter()

        quality_map = {
            "low": {"remove_images": False, "compress_images": False},
            "medium": {"remove_images": False, "compress_images": True},
            "high": {"remove_images": True, "compress_images": True},
        }
        opts = quality_map.get(quality, quality_map["medium"])

        for page in reader.pages:
            writer.add_page(page)

        # Remove metadata to reduce size
        if quality in ("medium", "high"):
            writer.metadata = None

        # Remove duplicate objects
        if quality == "high":
            writer.compress_identical_objects()

        with open(output_path, "wb") as f:
            writer.write(f)

        original_size = os.path.getsize(input_path)
        compressed_size = os.path.getsize(output_path)
        ratio = ((original_size - compressed_size) / original_size * 100) if original_size > 0 else 0

        return {
            "status": "success",
            "original_size_bytes": original_size,
            "compressed_size_bytes": compressed_size,
            "original_size_human": self._format_size(original_size),
            "compressed_size_human": self._format_size(compressed_size),
            "reduction_percent": round(ratio, 2),
            "quality": quality,
            "output_path": output_path,
        }

    # ─── Watermark Operations 水印操作 ───────────────────────────

    def add_watermark(
        self,
        input_path: str,
        output_path: str,
        text: str,
        opacity: float = 0.3,
        font_size: int = 36,
        angle: int = 45,
        layer: str = "background",
    ) -> Dict[str, Any]:
        """
        Add text watermark to all pages of a PDF.
        为PDF所有页面添加文字水印。

        Args:
            input_path: Input PDF file path
            output_path: Output file path
            text: Watermark text
            opacity: Watermark opacity (0.0-1.0)
            font_size: Font size for watermark text
            angle: Rotation angle in degrees
            layer: "background" or "foreground"

        Returns:
            Dict with operation result info
        """
        if not os.path.isfile(input_path):
            raise FileNotFoundError(f"PDF file not found: {input_path}")

        reader = PdfReader(input_path)
        writer = PdfWriter()

        # Create a watermark PDF with the text
        watermark_writer = PdfWriter()
        first_page = reader.pages[0]
        page_width = float(first_page.mediabox.width)
        page_height = float(first_page.mediabox.height)

        watermark_page = watermark_writer.add_blank_page(
            width=page_width, height=page_height
        )

        # Build watermark content using PDF operators
        # Use a simple approach: create text with rotation
        x_pos = page_width / 2 - len(text) * font_size * 0.2
        y_pos = page_height / 2

        watermark_content = (
            f"q\n"
            f"BT\n"
            f"1 1 1 rg\n"
            f"{font_size} Tf\n"
            f"{x_pos:.1f} {y_pos:.1f} Td\n"
            f"1 0 0 1 0 0 Tm\n"
            f"({text}) Tj\n"
            f"ET\n"
            f"Q\n"
        ).encode("latin-1")

        watermark_page[NameObject("/Contents")] = DecodedStreamObject()
        watermark_page["/Contents"].set_data(watermark_content)

        # Write watermark to a temp file and read it back
        import tempfile
        with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as tmp:
            tmp_watermark_path = tmp.name
        try:
            with open(tmp_watermark_path, "wb") as f:
                watermark_writer.write(f)

            watermark_reader = PdfReader(tmp_watermark_path)
            watermark_page_obj = watermark_reader.pages[0]

            for page in reader.pages:
                if layer == "background":
                    page.merge_page(watermark_page_obj)
                else:
                    # For foreground, we add the page first, then merge watermark on top
                    page.merge_page(watermark_page_obj)
                writer.add_page(page)

            with open(output_path, "wb") as f:
                writer.write(f)
        finally:
            if os.path.exists(tmp_watermark_path):
                os.unlink(tmp_watermark_path)

        return {
            "status": "success",
            "watermark_text": text,
            "opacity": opacity,
            "font_size": font_size,
            "angle": angle,
            "pages_watermarked": len(reader.pages),
            "output_path": output_path,
        }

    # ─── Page Numbers 页码操作 ──────────────────────────────────

    def add_page_numbers(
        self,
        input_path: str,
        output_path: str,
        position: str = "bottom-center",
        start_number: int = 1,
        font_size: int = 12,
        format_template: str = "{page}/{total}",
    ) -> Dict[str, Any]:
        """
        Add page numbers to a PDF file.
        为PDF文件添加页码。

        Args:
            input_path: Input PDF file path
            output_path: Output file path
            position: Position of page numbers
            start_number: Starting page number
            font_size: Font size
            format_template: Template for page number format

        Returns:
            Dict with operation result info
        """
        if not os.path.isfile(input_path):
            raise FileNotFoundError(f"PDF file not found: {input_path}")

        reader = PdfReader(input_path)
        writer = PdfWriter()
        total_pages = len(reader.pages)

        for i, page in enumerate(reader.pages):
            page_num = start_number + i
            text = format_template.format(page=page_num, total=total_pages)

            width = float(page.mediabox.width)
            height = float(page.mediabox.height)

            # Calculate position
            positions = {
                "bottom-center": (width / 2 - len(text) * font_size * 0.15, 30),
                "bottom-left": (50, 30),
                "bottom-right": (width - 50 - len(text) * font_size * 0.15, 30),
                "top-center": (width / 2 - len(text) * font_size * 0.15, height - 30),
                "top-left": (50, height - 30),
                "top-right": (width - 50 - len(text) * font_size * 0.15, height - 30),
            }
            x, y = positions.get(position, positions["bottom-center"])

            page_num_content = (
                f"q\n"
                f"BT\n"
                f"0 0 0 rg\n"
                f"{font_size} Tf\n"
                f"{x:.1f} {y:.1f} Td\n"
                f"({text}) Tj\n"
                f"ET\n"
                f"Q\n"
            ).encode("latin-1")

            # Create a temp watermark-like PDF for the page number
            import tempfile
            num_writer = PdfWriter()
            num_page = num_writer.add_blank_page(width=width, height=height)
            num_page[NameObject("/Contents")] = DecodedStreamObject()
            num_page["/Contents"].set_data(page_num_content)

            with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as tmp:
                tmp_num_path = tmp.name
            try:
                with open(tmp_num_path, "wb") as f:
                    num_writer.write(f)
                num_reader = PdfReader(tmp_num_path)
                page.merge_page(num_reader.pages[0])
            finally:
                if os.path.exists(tmp_num_path):
                    os.unlink(tmp_num_path)

            writer.add_page(page)

        with open(output_path, "wb") as f:
            writer.write(f)

        return {
            "status": "success",
            "pages_numbered": total_pages,
            "start_number": start_number,
            "position": position,
            "output_path": output_path,
        }

    # ─── Metadata Operations 元数据操作 ─────────────────────────

    def get_metadata(self, input_path: str) -> Dict[str, Any]:
        """
        Get PDF metadata information.
        获取PDF元数据信息。

        Args:
            input_path: Input PDF file path

        Returns:
            Dict with metadata info
        """
        if not os.path.isfile(input_path):
            raise FileNotFoundError(f"PDF file not found: {input_path}")

        reader = PdfReader(input_path)
        meta = reader.metadata

        info = {
            "status": "success",
            "file_path": input_path,
            "file_size_bytes": os.path.getsize(input_path),
            "file_size_human": self._format_size(os.path.getsize(input_path)),
            "total_pages": len(reader.pages),
            "metadata": {},
        }

        if meta:
            info["metadata"] = {
                "title": str(meta.title) if meta.title else None,
                "author": str(meta.author) if meta.author else None,
                "subject": str(meta.subject) if meta.subject else None,
                "creator": str(meta.creator) if meta.creator else None,
                "producer": str(meta.producer) if meta.producer else None,
                "creation_date": str(meta.creation_date) if meta.creation_date else None,
                "modification_date": str(meta.modification_date) if meta.modification_date else None,
            }

        # Get page dimensions
        if reader.pages:
            first_page = reader.pages[0]
            info["page_dimensions"] = {
                "width_pt": float(first_page.mediabox.width),
                "height_pt": float(first_page.mediabox.height),
                "width_in": round(float(first_page.mediabox.width) / 72, 2),
                "height_in": round(float(first_page.mediabox.height) / 72, 2),
            }

        # Check encryption
        info["is_encrypted"] = reader.is_encrypted

        return info

    def set_metadata(
        self,
        input_path: str,
        output_path: str,
        title: Optional[str] = None,
        author: Optional[str] = None,
        subject: Optional[str] = None,
        creator: Optional[str] = None,
        keywords: Optional[str] = None,
    ) -> Dict[str, Any]:
        """
        Set PDF metadata.
        设置PDF元数据。

        Args:
            input_path: Input PDF file path
            output_path: Output file path
            title: Document title
            author: Document author
            subject: Document subject
            creator: Document creator
            keywords: Keywords

        Returns:
            Dict with operation result info
        """
        if not os.path.isfile(input_path):
            raise FileNotFoundError(f"PDF file not found: {input_path}")

        reader = PdfReader(input_path)
        writer = PdfWriter()

        for page in reader.pages:
            writer.add_page(page)

        # Set metadata
        if title:
            writer.add_metadata({
                "/Title": title,
            })
        if author:
            writer.add_metadata({
                "/Author": author,
            })
        if subject:
            writer.add_metadata({
                "/Subject": subject,
            })
        if creator:
            writer.add_metadata({
                "/Creator": creator,
            })
        if keywords:
            writer.add_metadata({
                "/Keywords": keywords,
            })

        with open(output_path, "wb") as f:
            writer.write(f)

        return {
            "status": "success",
            "metadata_set": {
                "title": title,
                "author": author,
                "subject": subject,
                "creator": creator,
                "keywords": keywords,
            },
            "output_path": output_path,
        }

    # ─── Encrypt/Decrypt Operations 加密/解密操作 ──────────────

    def encrypt_file(
        self,
        input_path: str,
        output_path: str,
        password: str,
        owner_password: Optional[str] = None,
    ) -> Dict[str, Any]:
        """
        Encrypt a PDF file with password protection.
        使用密码保护加密PDF文件。

        Args:
            input_path: Input PDF file path
            output_path: Output file path
            password: User password for opening
            owner_password: Owner password for full access

        Returns:
            Dict with operation result info
        """
        if not os.path.isfile(input_path):
            raise FileNotFoundError(f"PDF file not found: {input_path}")

        reader = PdfReader(input_path)
        writer = PdfWriter()

        for page in reader.pages:
            writer.add_page(page)

        writer.encrypt(
            user_password=password,
            owner_password=owner_password or password,
        )

        with open(output_path, "wb") as f:
            writer.write(f)

        return {
            "status": "success",
            "output_path": output_path,
            "has_owner_password": owner_password is not None,
        }

    def decrypt_file(
        self,
        input_path: str,
        output_path: str,
        password: str,
    ) -> Dict[str, Any]:
        """
        Decrypt a password-protected PDF file.
        解密受密码保护的PDF文件。

        Args:
            input_path: Input PDF file path
            output_path: Output file path
            password: Password to decrypt

        Returns:
            Dict with operation result info
        """
        if not os.path.isfile(input_path):
            raise FileNotFoundError(f"PDF file not found: {input_path}")

        reader = PdfReader(input_path)

        if reader.is_encrypted:
            result = reader.decrypt(password)
            if result == 0:
                raise ValueError("Failed to decrypt PDF: incorrect password")

        writer = PdfWriter()

        for page in reader.pages:
            writer.add_page(page)

        with open(output_path, "wb") as f:
            writer.write(f)

        return {
            "status": "success",
            "output_path": output_path,
            "decrypted": True,
        }

    # ─── Text Extraction 文本提取 ────────────────────────────────

    def extract_text(
        self,
        input_path: str,
        output_path: Optional[str] = None,
        pages: Optional[List[int]] = None,
    ) -> Dict[str, Any]:
        """
        Extract text content from a PDF file.
        从PDF文件中提取文本内容。

        Args:
            input_path: Input PDF file path
            output_path: Optional output text file path
            pages: Specific page numbers to extract (1-indexed)

        Returns:
            Dict with extracted text and info
        """
        if not os.path.isfile(input_path):
            raise FileNotFoundError(f"PDF file not found: {input_path}")

        reader = PdfReader(input_path)
        total_pages = len(reader.pages)

        if reader.is_encrypted:
            raise ValueError("Cannot extract text from encrypted PDF. Decrypt it first.")

        page_range = pages if pages else list(range(1, total_pages + 1))
        all_text = []

        for page_num in page_range:
            if 1 <= page_num <= total_pages:
                page = reader.pages[page_num - 1]
                text = page.extract_text() or ""
                all_text.append(f"--- Page {page_num} ---\n{text}")

        full_text = "\n\n".join(all_text)

        if output_path:
            os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
            with open(output_path, "w", encoding="utf-8") as f:
                f.write(full_text)

        return {
            "status": "success",
            "pages_extracted": len(page_range),
            "total_pages": total_pages,
            "text_length": len(full_text),
            "output_file": output_path,
            "text_preview": full_text[:500] + "..." if len(full_text) > 500 else full_text,
        }

    # ─── Rotate Operations 旋转操作 ────────────────────────────

    def rotate_pages(
        self,
        input_path: str,
        output_path: str,
        angle: int = 90,
        pages: Optional[List[int]] = None,
    ) -> Dict[str, Any]:
        """
        Rotate pages in a PDF file.
        旋转PDF文件中的页面。

        Args:
            input_path: Input PDF file path
            output_path: Output file path
            angle: Rotation angle (90, 180, 270)
            pages: Specific page numbers to rotate (1-indexed), None = all

        Returns:
            Dict with operation result info
        """
        if not os.path.isfile(input_path):
            raise FileNotFoundError(f"PDF file not found: {input_path}")

        if angle not in (90, 180, 270):
            raise ValueError("Rotation angle must be 90, 180, or 270 degrees")

        reader = PdfReader(input_path)
        writer = PdfWriter()

        for i, page in enumerate(reader.pages):
            page_num = i + 1
            if pages is None or page_num in pages:
                page.rotate(angle)
            writer.add_page(page)

        with open(output_path, "wb") as f:
            writer.write(f)

        return {
            "status": "success",
            "angle": angle,
            "pages_rotated": len(pages) if pages else len(reader.pages),
            "total_pages": len(reader.pages),
            "output_path": output_path,
        }

    # ─── Extract Pages 提取页面 ──────────────────────────────────

    def extract_pages(
        self,
        input_path: str,
        output_path: str,
        pages: List[int],
    ) -> Dict[str, Any]:
        """
        Extract specific pages from a PDF into a new file.
        从PDF中提取指定页面到新文件。

        Args:
            input_path: Input PDF file path
            output_path: Output file path
            pages: Page numbers to extract (1-indexed)

        Returns:
            Dict with operation result info
        """
        if not os.path.isfile(input_path):
            raise FileNotFoundError(f"PDF file not found: {input_path}")

        reader = PdfReader(input_path)
        writer = PdfWriter()

        for page_num in sorted(set(pages)):
            if 1 <= page_num <= len(reader.pages):
                writer.add_page(reader.pages[page_num - 1])

        with open(output_path, "wb") as f:
            writer.write(f)

        return {
            "status": "success",
            "pages_extracted": len(pages),
            "output_path": output_path,
        }

    # ─── Batch Operations 批量操作 ────────────────────────────────

    def batch_compress(
        self,
        file_paths: List[str],
        output_dir: str,
        quality: str = "medium",
    ) -> Dict[str, Any]:
        """
        Batch compress multiple PDF files.
        批量压缩多个PDF文件。

        Args:
            file_paths: List of PDF file paths
            output_dir: Output directory
            quality: Compression quality

        Returns:
            Dict with batch result info
        """
        os.makedirs(output_dir, exist_ok=True)
        results = []

        for fp in file_paths:
            if not os.path.isfile(fp):
                results.append({"file": fp, "status": "error", "error": "File not found"})
                continue

            base_name = Path(fp).stem
            out_path = os.path.join(output_dir, f"{base_name}_compressed.pdf")

            try:
                result = self.compress_file(fp, out_path, quality)
                result["file"] = fp
                results.append(result)
            except Exception as e:
                results.append({"file": fp, "status": "error", "error": str(e)})

        success_count = sum(1 for r in results if r.get("status") == "success")

        return {
            "status": "success",
            "total_files": len(file_paths),
            "successful": success_count,
            "failed": len(file_paths) - success_count,
            "results": results,
            "output_dir": output_dir,
        }

    def batch_watermark(
        self,
        file_paths: List[str],
        output_dir: str,
        text: str,
        opacity: float = 0.3,
    ) -> Dict[str, Any]:
        """
        Batch add watermark to multiple PDF files.
        批量为多个PDF文件添加水印。

        Args:
            file_paths: List of PDF file paths
            output_dir: Output directory
            text: Watermark text
            opacity: Watermark opacity

        Returns:
            Dict with batch result info
        """
        os.makedirs(output_dir, exist_ok=True)
        results = []

        for fp in file_paths:
            if not os.path.isfile(fp):
                results.append({"file": fp, "status": "error", "error": "File not found"})
                continue

            base_name = Path(fp).stem
            out_path = os.path.join(output_dir, f"{base_name}_watermarked.pdf")

            try:
                result = self.add_watermark(fp, out_path, text, opacity)
                result["file"] = fp
                results.append(result)
            except Exception as e:
                results.append({"file": fp, "status": "error", "error": str(e)})

        success_count = sum(1 for r in results if r.get("status") == "success")

        return {
            "status": "success",
            "total_files": len(file_paths),
            "successful": success_count,
            "failed": len(file_paths) - success_count,
            "results": results,
            "output_dir": output_dir,
        }

    # ─── Utility Methods 工具方法 ───────────────────────────────

    @staticmethod
    def _format_size(size_bytes: int) -> str:
        """Format file size in human-readable format."""
        for unit in ("B", "KB", "MB", "GB"):
            if size_bytes < 1024:
                return f"{size_bytes:.2f} {unit}"
            size_bytes /= 1024
        return f"{size_bytes:.2f} TB"

    @staticmethod
    def _parse_page_range(range_str: str, max_page: int) -> List[int]:
        """Parse page range string like '1-5' or '1,3,5' or '1-3,5,7-9'."""
        pages = set()
        for part in range_str.split(","):
            part = part.strip()
            if "-" in part:
                start, end = part.split("-", 1)
                start = int(start.strip())
                end = int(end.strip())
                for p in range(max(1, start), min(max_page, end) + 1):
                    pages.add(p)
            else:
                p = int(part)
                if 1 <= p <= max_page:
                    pages.add(p)
        return sorted(pages)

    @staticmethod
    def validate_pdf(file_path: str) -> Dict[str, Any]:
        """
        Validate if a file is a proper PDF.
        验证文件是否为有效的PDF文件。

        Args:
            file_path: File path to validate

        Returns:
            Dict with validation result
        """
        if not os.path.isfile(file_path):
            return {"valid": False, "error": "File not found"}

        try:
            reader = PdfReader(file_path)
            if reader.is_encrypted:
                return {
                    "valid": True,
                    "encrypted": True,
                    "pages": len(reader.pages),
                    "warning": "PDF is encrypted",
                }

            return {
                "valid": True,
                "encrypted": False,
                "pages": len(reader.pages),
            }
        except Exception as e:
            return {"valid": False, "error": str(e)}
