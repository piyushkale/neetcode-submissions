class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        collection = {}

        for st in strs:
            n_str = "".join(sorted(st))

            if n_str not in collection:
                collection[n_str] = []
            
            collection[n_str].append(st)
        
        return list(collection.values())