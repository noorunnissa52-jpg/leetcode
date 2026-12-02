class Solution:
    def wordBreak(self, s: str, wordDict: list[str]) -> list[str]:
        word_set=set(wordDict)
        dp={}
        def solve(start):
            if start==len(s):
                return [""]
            if start in dp:
                return dp[start]
            result=[]
            for end in range(start+1,len(s)+1):
                word = s[start:end]
                if word in word_set:
                    remaining=solve(end)
                    for r in remaining:
                        if r == "":
                            result.append(word)
                        else:
                            result.append(word + " " + r)

            dp[start]=result
            return result
        return solve(0)