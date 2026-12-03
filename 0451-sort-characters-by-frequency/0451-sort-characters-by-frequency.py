class Solution:
    def frequencySort(self, s: str) -> str:
        freq={}
        for ch in s:
            freq[ch]=freq.get(ch,0)+1
        result=""
        while freq:
            max_char=""
            max_count=0
            for ch in freq:
                if freq[ch]>max_count:
                    max_count=freq[ch]
                    max_char=ch
            result+=max_char*max_count
            del freq[max_char]
        return result