class Solution:
    def mostWordsFound(self, sentences: list[str]) -> int:
        maximum=0
        for ch in sentences:
            words=ch.split()
            if len(words)>maximum:
                maximum=len(words)
        return maximum
