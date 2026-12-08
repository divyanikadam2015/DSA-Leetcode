import random

class RandomizedCollection:

    def __init__(self):
        self.nums = []
        self.pos = {}

    def insert(self, val: int) -> bool:
        not_present = val not in self.pos

        if val not in self.pos:
            self.pos[val] = set()

        self.pos[val].add(len(self.nums))
        self.nums.append(val)

        return not_present

    def remove(self, val: int) -> bool:
        if val not in self.pos or not self.pos[val]:
            return False

        idx = self.pos[val].pop()
        last = self.nums[-1]

        if idx != len(self.nums) - 1:
            self.pos[last].remove(len(self.nums) - 1)
            self.nums[idx] = last
            self.pos[last].add(idx)

        self.nums.pop()

        if not self.pos[val]:
            del self.pos[val]

        return True

    def getRandom(self) -> int:
        return random.choice(self.nums)