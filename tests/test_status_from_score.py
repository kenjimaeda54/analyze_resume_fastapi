from app.domain.enum.candidate_status import CandidateStatus
from app.domain.rules.status_from_score import APPROVAL_THRESHOLD, status_from_score


def test_at_threshold_is_approved():
    assert status_from_score(APPROVAL_THRESHOLD) == CandidateStatus.APPROVED


def test_above_threshold_is_approved():
    assert status_from_score(0.95) == CandidateStatus.APPROVED


def test_below_threshold_is_rejected():
    assert status_from_score(0.69) == CandidateStatus.REJECTED


def test_zero_is_rejected():
    assert status_from_score(0.0) == CandidateStatus.REJECTED
