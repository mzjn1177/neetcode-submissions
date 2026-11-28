class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        S = {}
        T = {}

        for x in s:
            if x not in S.keys():
                S[x] = 1
            else:
                S[x] += 1
        print(S)
        for x in t:
            if x not in T.keys():
                T[x] = 1
            else:
                T[x] += 1

        return S == T