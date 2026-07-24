def shout(text):
    """Convert text to uppercase and append exclamation marks."""
    return text.upper() + "!!!"


def reverse_string(text):
    """Reverse the given string."""
    return text[::-1]

def is_palindrome(text):
    """Check if the given string is a palindrome."""
    cleaned = text.replace(" ","").lower()
    return cleaned == cleaned[::-1]


