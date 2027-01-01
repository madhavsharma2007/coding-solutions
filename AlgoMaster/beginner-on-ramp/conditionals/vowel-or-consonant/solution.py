class Solution:
    def vowelOrConsonant(self, ch: str) -> str:
        if ch in ["a","e","i","o","u","A","E","I","O","U"]:
            return "Vowel"
        else:
            return "Consonant"
