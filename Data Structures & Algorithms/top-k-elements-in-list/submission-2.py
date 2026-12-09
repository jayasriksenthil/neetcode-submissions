from itertools import islice
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        freq={}
        for i in range(len(nums)):
            if nums[i] in freq:
                freq[nums[i]]+=1
            else:
                freq[nums[i]] = 1
        lst=[]
        freq=dict(sorted(freq.items(), key=lambda item: item[1],reverse=True))
        
        lst=list(islice(freq.keys(),0,k))


            

        return lst
            
        