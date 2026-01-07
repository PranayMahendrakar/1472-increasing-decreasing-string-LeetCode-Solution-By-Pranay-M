class Solution:
    def sortString(self, s: str) -> str:
        from collections import Counter
        count = Counter(s)
        result = []
        
        while len(result) < len(s):
            # Step 1-3: Pick smallest to largest
            for c in sorted(count.keys()):
                if count[c] > 0:
                    result.append(c)
                    count[c] -= 1
            
            # Step 4-6: Pick largest to smallest
            for c in sorted(count.keys(), reverse=True):
                if count[c] > 0:
                    result.append(c)
                    count[c] -= 1
        
        return ''.join(result)