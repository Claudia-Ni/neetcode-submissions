class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        Map = defaultdict(list)
        for i in strs:
            count = [0]*26
            for char in i:
                count[ord(char)-ord("a")]+=1
            key = tuple(count)
            Map[key].append(i)

        return list(Map.values())