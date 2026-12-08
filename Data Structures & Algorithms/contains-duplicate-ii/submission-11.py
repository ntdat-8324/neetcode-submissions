class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        # 1. Brute Force
        # for i in range(len(nums)):
        #     for j in range(i+1, min(len(nums), i + k + 1)):
        #         if (nums[i] == nums[j]): return True
        # return False

        # 2. Hash Map
        # dict = {}

        # for i in range(len(nums)):
        #     if nums[i] in dict and abs(dict[nums[i]] - i) <= k:
        #         return True
        #     dict[nums[i]] = i
        # return False

        # 3. Hash Set
        _set = set()
        l = 0
        for r in range(len(nums)):
            if r - l > k:
                _set.remove(nums[l])
                l += 1
            if nums[r] in _set:
                return True
            _set.add(nums[r])
        return False



