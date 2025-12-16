"""
Scorer module for calculating lead scores and match status
"""
from typing import List, Optional


def calculate_seniority_score(detected_seniority: Optional[str], target_seniorities: List[str]) -> int:
    """
    Calculate seniority score based on match with target levels.

    Args:
        detected_seniority: The detected seniority level
        target_seniorities: List of target seniority levels selected by user

    Returns:
        25 if match found, 0 otherwise
    """
    if not detected_seniority or not target_seniorities:
        return 0

    return 25 if detected_seniority in target_seniorities else 0


def calculate_job_function_score(job_functions: List[str], match_details: List[dict]) -> int:
    """
    Calculate job function score based on match quality.

    Args:
        job_functions: List of detected job functions (max 2)
        match_details: List of match detail dicts from matcher

    Returns:
        Score between 0-75
    """
    if not job_functions or not match_details:
        return 0

    # Full match: Strong exact match with long keyword
    best_match = match_details[0]
    if best_match['match_type'] == 'exact' and best_match['score'] >= 10:
        return 75

    # Partial match: Exact match but shorter keyword
    if best_match['match_type'] == 'exact':
        # Score between 25-50 based on keyword length
        score = min(50, max(25, best_match['score'] * 3))
        return score

    return 0


def calculate_total_score(seniority_score: int, job_function_score: int) -> int:
    """
    Calculate total score (sum of seniority and job function scores).

    Args:
        seniority_score: Score from seniority matching (0-25)
        job_function_score: Score from job function matching (0-75)

    Returns:
        Total score (0-100)
    """
    return min(100, seniority_score + job_function_score)


def determine_match_status(total_score: int) -> str:
    """
    Determine match status based on total score.

    Args:
        total_score: Total score (0-100)

    Returns:
        Match status: "no match", "partial match", or "full match"
    """
    if total_score >= 75:
        return "full match"
    elif total_score >= 25:
        return "partial match"
    else:
        return "no match"


def score_lead(
    detected_seniority: Optional[str],
    target_seniorities: List[str],
    job_functions: List[str],
    match_details: List[dict]
) -> dict:
    """
    Calculate all scores and match status for a single lead.

    Args:
        detected_seniority: The detected seniority level
        target_seniorities: List of target seniority levels
        job_functions: List of detected job functions
        match_details: List of match detail dicts

    Returns:
        Dict with seniority_score, job_function_score, total_score, match_status
    """
    seniority_score = calculate_seniority_score(detected_seniority, target_seniorities)
    job_function_score = calculate_job_function_score(job_functions, match_details)
    total_score = calculate_total_score(seniority_score, job_function_score)
    match_status = determine_match_status(total_score)

    return {
        'seniority_score': seniority_score,
        'job_function_score': job_function_score,
        'total_score': total_score,
        'match_status': match_status
    }
