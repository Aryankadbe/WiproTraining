def are_anagrams(s1, s2):
    # Remove spaces and convert to lowercase
    s1 = s1.replace(" ", "").lower()
    s2 = s2.replace(" ", "").lower()

    # If lengths differ, they cannot be anagrams
    if len(s1) != len(s2):
        return "Not Anagrams"

    count = {}

    # Count characters in first string
    for ch in s1:
        count[ch] = count.get(ch, 0) + 1

    # Decrease count using second string
    for ch in s2:
        if ch not in count:
            return "Not Anagrams"
        count[ch] -= 1

    # Check if all counts are zero
    for value in count.values():
        if value != 0:
            return "Not Anagrams"

    return "Anagrams"
