class Twitter:

    def __init__(self):
        self.time = 0
        self.tweet_map = defaultdict(list)
        self.followee_relantionship = defaultdict(set)
        

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.time += 1
        self.tweet_map[userId].append((self.time, tweetId))

    def getNewsFeed(self, userId: int) -> List[int]:
        heap = []
        result = []

        users = self.followee_relantionship[userId].union({userId})

        for user in users:
            if self.tweet_map[user]:
                index = len(self.tweet_map[user]) - 1 
                
                timestamp, tweetId = self.tweet_map[user][index]
                heap.append((-timestamp, tweetId, user, index))
        
        heapq.heapify(heap)

        while heap and len(result) < 10:
            _, tweetId, userId, index = heapq.heappop(heap)

            result.append(tweetId)
            index -= 1

            if index >= 0:
                time, tweetId = self.tweet_map[userId][index]
                heapq.heappush(heap, (-time, tweetId, userId, index))
        return result

    def follow(self, followerId: int, followeeId: int) -> None:
        self.followee_relantionship[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.followee_relantionship[followerId].discard(followeeId)
