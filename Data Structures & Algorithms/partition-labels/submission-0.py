class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        out = []
        last = {} # store last index of each character

        # if an element has not been seen, start a new substring
        # otherwise, add to an existing substring with that element

        for i, c in enumerate(s):
            last[c] =  i # replace idx each time so we store the last one

        start = 0
        lastIdx = 0
        for i, c in enumerate(s):
            lastIdx = max(lastIdx, last[c])

            size = lastIdx - start + 1
            if i == lastIdx:
                start = i + 1
                out.append(size)
                size = 0

        return out

            