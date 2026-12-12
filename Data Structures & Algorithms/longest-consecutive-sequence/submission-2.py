class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        '''
        I need to find a number N that potentially has the sequence im looking for. The way im thinking is i go through the list since its O(n) i can only have one loop. im guessing going through all the numbers and maybe seeing n+1 if its there add it to a list or a has and then just return the length. 
        '''

        longseq = 0
        numseq = set(nums)

        for i in range(len(nums)):
            if nums[i] - 1 not in numseq:
                startval = nums[i]
                seqlength = 0
                while startval in numseq:
                    startval += 1
                    seqlength += 1
                longseq = max(seqlength, longseq)
                    
        
        return longseq
             