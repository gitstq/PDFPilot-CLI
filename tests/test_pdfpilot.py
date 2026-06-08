"""
PDFPilot-CLI - Test Suite
PDFPilot-CLI 测试套件

Comprehensive tests for all PDF operations.
所有PDF操作的全面测试。
"""

import os
import sys
import tempfile
import shutil
import pytest

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from pdfpilot.engine import PDFEngine


class TestPDFEngine:
    """Test suite for PDFEngine core operations."""

    @pytest.fixture
    def engine(self):
        """Create a PDFEngine instance."""
        return PDFEngine()

    @pytest.fixture
    def sample_pdf(self, tmp_path):
        """Create a sample PDF file for testing."""
        from pypdf import PdfWriter

        pdf_path = str(tmp_path / "test_sample.pdf")
        writer = PdfWriter()
        writer.add_blank_page(width=612, height=792)  # Letter size
        writer.add_blank_page(width=612, height=792)
        writer.add_blank_page(width=612, height=792)

        with open(pdf_path, "wb") as f:
            writer.write(f)

        return pdf_path

    @pytest.fixture
    def sample_pdf_2(self, tmp_path):
        """Create a second sample PDF for merge testing."""
        from pypdf import PdfWriter

        pdf_path = str(tmp_path / "test_sample_2.pdf")
        writer = PdfWriter()
        writer.add_blank_page(width=612, height=792)

        with open(pdf_path, "wb") as f:
            writer.write(f)

        return pdf_path

    # ─── Test Utility Methods ──────────────────────────────────

    def test_format_size(self, engine):
        """Test file size formatting."""
        assert engine._format_size(500) == "500.00 B"
        assert engine._format_size(1024) == "1.00 KB"
        assert engine._format_size(1048576) == "1.00 MB"
        assert engine._format_size(1073741824) == "1.00 GB"

    def test_parse_page_range(self, engine):
        """Test page range parsing."""
        assert engine._parse_page_range("1-3", 10) == [1, 2, 3]
        assert engine._parse_page_range("1,3,5", 10) == [1, 3, 5]
        assert engine._parse_page_range("1-3,5,7-9", 10) == [1, 2, 3, 5, 7, 8, 9]
        assert engine._parse_page_range("1-100", 5) == [1, 2, 3, 4, 5]

    # ─── Test Validate ─────────────────────────────────────────

    def test_validate_pdf_valid(self, engine, sample_pdf):
        """Test validating a valid PDF."""
        result = engine.validate_pdf(sample_pdf)
        assert result["valid"] is True
        assert result["encrypted"] is False
        assert result["pages"] == 3

    def test_validate_pdf_not_found(self, engine):
        """Test validating a non-existent file."""
        result = engine.validate_pdf("/nonexistent/file.pdf")
        assert result["valid"] is False

    # ─── Test Merge ────────────────────────────────────────────

    def test_merge_files(self, engine, sample_pdf, sample_pdf_2, tmp_path):
        """Test merging two PDF files."""
        output = str(tmp_path / "merged.pdf")
        result = engine.merge_files(
            file_paths=[sample_pdf, sample_pdf_2],
            output_path=output,
        )
        assert result["status"] == "success"
        assert result["files_merged"] == 2
        assert result["total_pages"] == 4
        assert os.path.isfile(output)

    def test_merge_single_file(self, engine, sample_pdf, tmp_path):
        """Test merging a single file."""
        output = str(tmp_path / "merged.pdf")
        result = engine.merge_files(
            file_paths=[sample_pdf],
            output_path=output,
        )
        assert result["status"] == "success"
        assert result["total_pages"] == 3

    def test_merge_no_files(self, engine):
        """Test merging with no files raises error."""
        with pytest.raises(ValueError, match="No PDF files"):
            engine.merge_files([], "output.pdf")

    def test_merge_nonexistent_file(self, engine):
        """Test merging with non-existent file raises error."""
        with pytest.raises(FileNotFoundError):
            engine.merge_files(["/nonexistent.pdf"], "output.pdf")

    # ─── Test Split ────────────────────────────────────────────

    def test_split_each_page(self, engine, sample_pdf, tmp_path):
        """Test splitting PDF into individual pages."""
        output_dir = str(tmp_path / "split")
        result = engine.split_file(
            input_path=sample_pdf,
            output_dir=output_dir,
            each_page=True,
        )
        assert result["status"] == "success"
        assert result["output_files"] == 3

    def test_split_by_ranges(self, engine, sample_pdf, tmp_path):
        """Test splitting PDF by page ranges."""
        output_dir = str(tmp_path / "split_ranges")
        result = engine.split_file(
            input_path=sample_pdf,
            output_dir=output_dir,
            ranges=["1-2"],
        )
        assert result["status"] == "success"
        assert result["output_files"] == 1

    def test_split_no_mode(self, engine, sample_pdf, tmp_path):
        """Test splitting without specifying mode raises error."""
        with pytest.raises(ValueError, match="Must specify"):
            engine.split_file(
                input_path=sample_pdf,
                output_dir=str(tmp_path / "out"),
            )

    # ─── Test Compress ────────────────────────────────────────

    def test_compress_file(self, engine, sample_pdf, tmp_path):
        """Test compressing a PDF file."""
        output = str(tmp_path / "compressed.pdf")
        result = engine.compress_file(
            input_path=sample_pdf,
            output_path=output,
            quality="medium",
        )
        assert result["status"] == "success"
        assert os.path.isfile(output)
        assert result["quality"] == "medium"

    # ─── Test Watermark ───────────────────────────────────────

    def test_add_watermark(self, engine, sample_pdf, tmp_path):
        """Test adding watermark to PDF."""
        output = str(tmp_path / "watermarked.pdf")
        result = engine.add_watermark(
            input_path=sample_pdf,
            output_path=output,
            text="CONFIDENTIAL",
            opacity=0.3,
        )
        assert result["status"] == "success"
        assert result["watermark_text"] == "CONFIDENTIAL"
        assert result["pages_watermarked"] == 3
        assert os.path.isfile(output)

    # ─── Test Page Numbers ────────────────────────────────────

    def test_add_page_numbers(self, engine, sample_pdf, tmp_path):
        """Test adding page numbers to PDF."""
        output = str(tmp_path / "numbered.pdf")
        result = engine.add_page_numbers(
            input_path=sample_pdf,
            output_path=output,
            position="bottom-center",
        )
        assert result["status"] == "success"
        assert result["pages_numbered"] == 3
        assert os.path.isfile(output)

    # ─── Test Metadata ─────────────────────────────────────────

    def test_get_metadata(self, engine, sample_pdf):
        """Test getting PDF metadata."""
        result = engine.get_metadata(input_path=sample_pdf)
        assert result["status"] == "success"
        assert result["total_pages"] == 3
        assert "page_dimensions" in result

    def test_set_metadata(self, engine, sample_pdf, tmp_path):
        """Test setting PDF metadata."""
        output = str(tmp_path / "meta_set.pdf")
        result = engine.set_metadata(
            input_path=sample_pdf,
            output_path=output,
            title="Test Title",
            author="Test Author",
        )
        assert result["status"] == "success"
        assert result["metadata_set"]["title"] == "Test Title"
        assert os.path.isfile(output)

    # ─── Test Encrypt/Decrypt ─────────────────────────────────

    def test_encrypt_file(self, engine, sample_pdf, tmp_path):
        """Test encrypting a PDF file."""
        output = str(tmp_path / "encrypted.pdf")
        result = engine.encrypt_file(
            input_path=sample_pdf,
            output_path=output,
            password="test123",
        )
        assert result["status"] == "success"
        assert os.path.isfile(output)

    def test_decrypt_file(self, engine, sample_pdf, tmp_path):
        """Test encrypting then decrypting a PDF."""
        encrypted = str(tmp_path / "encrypted.pdf")
        decrypted = str(tmp_path / "decrypted.pdf")

        engine.encrypt_file(sample_pdf, encrypted, "password")
        result = engine.decrypt_file(encrypted, decrypted, "password")
        assert result["status"] == "success"
        assert result["decrypted"] is True
        assert os.path.isfile(decrypted)

    def test_decrypt_wrong_password(self, engine, sample_pdf, tmp_path):
        """Test decrypting with wrong password raises error."""
        encrypted = str(tmp_path / "encrypted.pdf")
        decrypted = str(tmp_path / "decrypted.pdf")

        engine.encrypt_file(sample_pdf, encrypted, "correct")

        with pytest.raises(ValueError, match="incorrect password"):
            engine.decrypt_file(encrypted, decrypted, "wrong")

    # ─── Test Text Extraction ──────────────────────────────────

    def test_extract_text(self, engine, sample_pdf, tmp_path):
        """Test extracting text from PDF."""
        result = engine.extract_text(
            input_path=sample_pdf,
        )
        assert result["status"] == "success"
        assert result["pages_extracted"] == 3

    def test_extract_text_to_file(self, engine, sample_pdf, tmp_path):
        """Test extracting text to file."""
        output = str(tmp_path / "text.txt")
        result = engine.extract_text(
            input_path=sample_pdf,
            output_path=output,
        )
        assert result["status"] == "success"
        assert os.path.isfile(output)

    # ─── Test Rotate ──────────────────────────────────────────

    def test_rotate_pages(self, engine, sample_pdf, tmp_path):
        """Test rotating PDF pages."""
        output = str(tmp_path / "rotated.pdf")
        result = engine.rotate_pages(
            input_path=sample_pdf,
            output_path=output,
            angle=90,
        )
        assert result["status"] == "success"
        assert result["pages_rotated"] == 3
        assert os.path.isfile(output)

    def test_rotate_invalid_angle(self, engine, sample_pdf, tmp_path):
        """Test rotating with invalid angle raises error."""
        with pytest.raises(ValueError, match="must be 90, 180, or 270"):
            engine.rotate_pages(sample_pdf, str(tmp_path / "out.pdf"), angle=45)

    # ─── Test Extract Pages ────────────────────────────────────

    def test_extract_pages(self, engine, sample_pdf, tmp_path):
        """Test extracting specific pages."""
        output = str(tmp_path / "extracted.pdf")
        result = engine.extract_pages(
            input_path=sample_pdf,
            output_path=output,
            pages=[1, 3],
        )
        assert result["status"] == "success"
        assert result["pages_extracted"] == 2
        assert os.path.isfile(output)

    # ─── Test Batch Operations ─────────────────────────────────

    def test_batch_compress(self, engine, sample_pdf, sample_pdf_2, tmp_path):
        """Test batch compressing PDF files."""
        output_dir = str(tmp_path / "batch_compressed")
        result = engine.batch_compress(
            file_paths=[sample_pdf, sample_pdf_2],
            output_dir=output_dir,
            quality="medium",
        )
        assert result["status"] == "success"
        assert result["successful"] == 2
        assert result["failed"] == 0

    def test_batch_watermark(self, engine, sample_pdf, sample_pdf_2, tmp_path):
        """Test batch adding watermarks."""
        output_dir = str(tmp_path / "batch_watermarked")
        result = engine.batch_watermark(
            file_paths=[sample_pdf, sample_pdf_2],
            output_dir=output_dir,
            text="DRAFT",
        )
        assert result["status"] == "success"
        assert result["successful"] == 2

    def test_batch_with_invalid_file(self, engine, sample_pdf, tmp_path):
        """Test batch operation with non-existent file."""
        output_dir = str(tmp_path / "batch_fail")
        result = engine.batch_compress(
            file_paths=[sample_pdf, "/nonexistent.pdf"],
            output_dir=output_dir,
        )
        assert result["successful"] == 1
        assert result["failed"] == 1


class TestCLI:
    """Test suite for CLI interface."""

    def test_version(self):
        """Test version flag."""
        import subprocess
        result = subprocess.run(
            [sys.executable, "-m", "pdfpilot.cli", "--version"],
            capture_output=True,
            text=True,
            cwd=os.path.join(os.path.dirname(__file__), "..", "src"),
            env={**os.environ, "PYTHONPATH": os.path.join(os.path.dirname(__file__), "..", "src")},
        )
        assert "1.0.0" in result.stdout or "1.0.0" in result.stderr

    def test_no_command(self):
        """Test running without command shows help."""
        import subprocess
        result = subprocess.run(
            [sys.executable, "-m", "pdfpilot.cli"],
            capture_output=True,
            text=True,
            cwd=os.path.join(os.path.dirname(__file__), "..", "src"),
            env={**os.environ, "PYTHONPATH": os.path.join(os.path.dirname(__file__), "..", "src")},
        )
        assert result.returncode == 0


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
