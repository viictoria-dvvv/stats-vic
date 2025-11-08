import re
from collections import Counter

INFILENAME = "pride-and-prejudice.txt"


def load_text():
    """
    Loads the full text of Pride & Prejudice, returns text as single string.
    """
    with open(INFILENAME, 'r', encoding='utf-8') as f:
        text = f.read()
    return text


def find_surnames(text):
    """
    Returns a list containing all instances of surnames detected in the given text.
    This function *does not* handle names broken across lines.
    """
    pattern = r'\b(Mr|Mrs|Miss|Lady)\.\s+([A-Z][a-z]+)\b'
    matches = re.findall(pattern, text)
    surnames = [surname for (_, surname) in matches]
    return surnames


def find_surnames_enhanced(text):
    """
    Returns a list containing all instances of surnames detected in the given text.
    This function *does* handle names which are broken across lines.
    """
    #want to join instances where line breaks happen over title & surname
    text = re.sub(r'\b(Mr|Mrs|Miss|Lady)\.\s*\n\s*([A-Z][a-z]+)', r'\1. \2', text)

    pattern = r'\b(Mr|Mrs|Miss|Lady)\.\s+([A-Z][a-z]+)\b'
    matches = re.findall(pattern, text)
    surnames = [surname for (_, surname) in matches]
    return surnames


def find_given_names(text):
    """
    Returns a list containing all instances of given names detected in the given text.
    """
    #Approach: Female names, look for 'Miss <Name>' maybe followed by a surname, exclude known surnames
    """
    """ 
    excluded_surnames = {'Bennet', 'Darcy', 'Collins', 'Gardiner', 'Bingley',
                         'Wickham', 'Hurst', 'Musgrove', 'Norris', 'Philips', 'Rushworth'}

    # Capture female given names: Miss <GivenName> optionally followed by surname
    pattern = r'Miss\s+([A-Z][a-z]+)'
    matches = re.findall(pattern, text)

    # Filter out known surnames
    given_names = [name for name in matches if name not in excluded_surnames]

    return given_names


def find_surnames_by_chapter(text):
    """
    Returns a table of surname instances divided by chapter.
    Count surname frequency per chapter. Return list of counter objects per chapter.
    """
    #split by ch. headings, skipping preface
    chapters = re.split(r'CHAPTER\s+[IVXLCDM]+\.?\s*', text, flags=re.IGNORECASE)[1:]
    
    # Remove any empty chapters and strip leading/trailing whitespace
    chapters = [ch.strip() for ch in chapters if ch.strip()]

    results = []
    for chapter in chapters:
        # Use the enhanced surname extraction to handle line breaks
        surnames = find_surnames_enhanced(chapter)
        chapter_counts = Counter(surnames)
        results.append(chapter_counts)

    return results

