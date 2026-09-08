class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # create result array
        res = defaultdict(list)

        # for each word in strs
        for words in strs:
            # count how many chars there are
            count = [0] * 26 #a....z

            # for each char in words
            for char in words: 
            # count how many times they appear in each word, can do this using ascii,   and increment
                count[ord(char) - ord("a")] +=1
        # append the count of each word to the result
            res[tuple(count)].append(words)
        # return the list of values of the result
        return list(res.values())
