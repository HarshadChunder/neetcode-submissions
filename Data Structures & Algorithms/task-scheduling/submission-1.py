import heapq
from collections import deque, Counter

class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        cycles = 0
        task_counter = Counter(tasks)
        scheduler = [(-count, letter) for letter, count in task_counter.items()]
        heapq.heapify(scheduler)
        queue = deque()

        while len(scheduler) > 0 or len(queue) > 0:
            cycles += 1

            if queue and queue[0][0] == cycles:
                next_cycle, letter = queue.popleft()
                heapq.heappush(scheduler, (-task_counter[letter], letter))

            if scheduler:
                count, letter = heapq.heappop(scheduler)
                task_counter[letter] -= 1
                if task_counter[letter] > 0:
                    queue.append((cycles + n + 1, letter))

        return cycles
                