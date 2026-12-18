import pytest

from app.domain.exception.resume.resume_exception_extension_handler import (
    ResumeInvalidExtensionException,
)
from app.infrastructure.storage.validators.validate_resume_extension import (
    DOC_MAGIC,
    DOCX_MAGIC,
    PDF_MAGIC,
    validate_resume_extension,
)


def test_pdf_by_magic_bytes():
    assert validate_resume_extension(PDF_MAGIC + b"rest", "application/pdf") == "pdf"


def test_docx_by_magic_bytes():
    assert (
        validate_resume_extension(
            DOCX_MAGIC + b"rest",
            "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
        )
        == "docx"
    )


def test_doc_by_magic_bytes():
    assert validate_resume_extension(DOC_MAGIC + b"rest", "application/msword") == "doc"


def test_missing_content_type_rejected():
    with pytest.raises(ResumeInvalidExtensionException):
        validate_resume_extension(PDF_MAGIC + b"rest", None)


def test_mismatched_magic_bytes_rejected():
    with pytest.raises(ResumeInvalidExtensionException):
        validate_resume_extension(b"not a pdf", "application/pdf")


def test_unknown_content_type_rejected():
    with pytest.raises(ResumeInvalidExtensionException):
        validate_resume_extension(PDF_MAGIC + b"rest", "image/png")
