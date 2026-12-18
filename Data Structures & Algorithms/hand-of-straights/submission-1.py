class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        # min val of one or more groups based on freq
        frequency = {}
        for num in hand:
            frequency[num] = frequency.get(num, 0) + 1
        
        # sort array, form groups by decrementing the freq of element at each step
        # if we can't form a group, return False immediately

        hand.sort()
        for num in hand:
            if frequency[num] == 0:
                # skip, earlier group used it
                continue
            
            # if count is missing (not in frequency) or 0, return false
            for i in range(num, num + groupSize):
                if i not in frequency or frequency[i] == 0:
                    return False
                frequency[i] -= 1 

        return True
