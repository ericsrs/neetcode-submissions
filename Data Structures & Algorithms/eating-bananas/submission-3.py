class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        r = max(piles)
        l = 1
        if h == len(piles):
            return r

        res = r

        while(l <= r):
            mid = int((r + l) / 2)

            time = 0
            for p in piles:
                time += math.ceil(float(p) / mid)

            if time > h:
                l = mid + 1
            elif time <= h:
                r = mid - 1
                res = mid

        return res


            


        


        