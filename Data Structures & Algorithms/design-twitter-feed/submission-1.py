import heapq
from collections import defaultdict

class Twitter:

    def __init__(self):
        self.following = defaultdict(set)
        self.tweets = defaultdict(list)
        self.time = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.time += 1
        self.tweets[userId].append((-self.time, tweetId))

    def getNewsFeed(self, userId: int) -> List[int]:
        newsFeed = []
        recentTweets = []
        
        if userId not in self.following[userId]:
            newsFeed.extend(self.tweets[userId])
        
        for following in self.following[userId]:
            newsFeed.extend(self.tweets[following])

        heapq.heapify(newsFeed)

        for _ in range(min(10, len(newsFeed))):
            time, tweetId = heapq.heappop(newsFeed)
            recentTweets.append(tweetId)

        return recentTweets

    def follow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].discard(followeeId)
        
