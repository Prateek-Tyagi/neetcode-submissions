class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        # count the frequency of each task
        count = Counter(tasks)

        # build the Maxheap. we negelate values for making min heap a max heap
        maxHeap = [-cnt for cnt in count.values()]
        heapq.heapify(maxHeap)

        # initise the queue and set the time to zero
        q = deque()
        time = 0

        # process untill maxHeap and queue have something
        while maxHeap or q:
           # increase the time unit in each iteration
            time += 1
             # push the tasks from queue to heap for processing
            if q and q[0][1] <= time:
                heapq.heappush(maxHeap, q.popleft()[0])

            # execute the task
            if maxHeap:
                cnt = heapq.heappop(maxHeap)
                cnt += 1

                # push tasks to queue if cooldown is required
                if cnt != 0:
                    q.append([cnt, time + n + 1])

        return time
            