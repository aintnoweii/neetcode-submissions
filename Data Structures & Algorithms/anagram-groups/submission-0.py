class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dict = {}

        for i, word in enumerate(strs):
            sorted_word = ''.join(sorted(word))
            if sorted_word in dict:
                dict[sorted_word].append(i)
            else:
                dict[sorted_word] = [i]

        output = []
        for key, value in dict.items():
            output.append(list(map(lambda x: strs[x], value)))
        return output