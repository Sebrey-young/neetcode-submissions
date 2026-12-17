class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list)

        for words in strs:
            count = [0] * 26

            for char in words:
                count[ord(char) - ord("a")] += 1

            res[tuple(count)].append(words)

        return list(res.values())