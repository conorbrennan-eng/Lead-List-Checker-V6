"""
Matcher module for seniority and job function detection
"""
import re
from typing import List, Tuple, Optional
from config import SENIORITY_KEYWORDS, JOB_FUNCTION_KEYWORDS


def detect_seniority(title: str) -> Optional[str]:
    """
    Detect seniority level from job title using exact keyword matching.
    Returns the first matching seniority level or None.

    Priority order: C-Level > Vice President > Director > Head of > Manager
    """
    if not title or not isinstance(title, str):
        return None

    title_lower = title.lower()

    # Check each seniority level in priority order
    for seniority_level in ["C-Level", "Vice President", "Director", "Head of", "Manager"]:
        keywords = SENIORITY_KEYWORDS[seniority_level]

        # Sort keywords by length (longest first) for better matching
        sorted_keywords = sorted(keywords, key=len, reverse=True)

        for keyword in sorted_keywords:
            keyword_lower = keyword.lower()

            # Use word boundary matching for exact matches
            # This prevents partial matches like "direct" matching "director"
            pattern = r'\b' + re.escape(keyword_lower) + r'\b'

            if re.search(pattern, title_lower):
                return seniority_level

    return None


def detect_job_functions(title: str) -> Tuple[List[str], List[dict]]:
    """
    Detect job functions from job title using keyword matching.
    Returns up to 2 best matching job functions and match details.

    Returns:
        Tuple of (matched_functions, match_details)
        - matched_functions: List of up to 2 job function names
        - match_details: List of dicts with match information (function, keyword, match_type, score)
    """
    if not title or not isinstance(title, str):
        return [], []

    title_lower = title.lower()
    matches = []

    # Check each job function
    for function_name, keywords in JOB_FUNCTION_KEYWORDS.items():
        # Sort keywords by length (longest first) to prioritize exact phrase matches
        sorted_keywords = sorted(keywords, key=len, reverse=True)

        for keyword in sorted_keywords:
            keyword_lower = keyword.lower()

            # Try exact match first (with word boundaries)
            pattern = r'\b' + re.escape(keyword_lower) + r'\b'
            if re.search(pattern, title_lower):
                match_score = len(keyword)  # Longer matches score higher
                matches.append({
                    'function': function_name,
                    'keyword': keyword,
                    'match_type': 'exact',
                    'score': match_score
                })
                break  # Found a match for this function, move to next function

    # Sort matches by score (longest/best matches first)
    matches.sort(key=lambda x: x['score'], reverse=True)

    # Return up to 2 best matches
    matched_functions = []
    seen_functions = set()

    for match in matches:
        if match['function'] not in seen_functions:
            matched_functions.append(match['function'])
            seen_functions.add(match['function'])
            if len(matched_functions) >= 2:
                break

    return matched_functions, matches[:2] if matches else []


def calculate_job_function_score(match_details: List[dict]) -> Tuple[int, str]:
    """
    Calculate job function score based on match quality.

    Returns:
        Tuple of (score, match_quality)
        - score: 0-75 points
        - match_quality: 'full', 'partial', or 'none'
    """
    if not match_details:
        return 0, 'none'

    # Full match: Strong exact match with long keyword
    best_match = match_details[0]
    if best_match['match_type'] == 'exact' and best_match['score'] >= 10:
        return 75, 'full'

    # Partial match: Exact match but shorter keyword
    if best_match['match_type'] == 'exact':
        # Score between 25-50 based on keyword length
        score = min(50, max(25, best_match['score'] * 3))
        return score, 'partial'

    return 0, 'none'


def batch_process_titles(titles: List[str]) -> List[dict]:
    """
    Process a batch of titles and return detection results.

    Args:
        titles: List of job title strings

    Returns:
        List of dicts with keys: title, seniority, job_functions, match_details
    """
    results = []

    for title in titles:
        seniority = detect_seniority(title)
        job_functions, match_details = detect_job_functions(title)

        results.append({
            'title': title,
            'seniority': seniority,
            'job_functions': job_functions,
            'match_details': match_details
        })

    return results
