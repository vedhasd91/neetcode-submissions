class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        res = defaultdict(list)

        whash = [0]*26

        for word in strs:
            for c in word:
                whash[ord(c)-ord('a')] += 1
            res[tuple(whash)].append(word)
            whash = [0] * 26

        return list(res.values())


        