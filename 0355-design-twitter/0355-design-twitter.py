class Twitter:

    def __init__(self):
        self.tweets={}
        self.following={}
        self.time=0

    def postTweet(self, userId: int, tweetId: int) -> None:
        if userId not in self.tweets:
            self.tweets[userId]=[]
        self.tweets[userId].append((self.time,tweetId))
        self.time+=1
        
    def getNewsFeed(self, userId: int) -> list[int]:
        result=[]
        users=self.following.get(userId,set()).copy()
        users.add(userId)
        for user in users:
            if user in self.tweets:
                result.extend(self.tweets[user])
        result.sort(reverse=True)
        return [tweet[1] for tweet in result[:10]]

    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId not in self.following:
            self.following[followerId]=set()
        self.following[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followerId in self.following:
            self.following[followerId].discard(followeeId)


# Your Twitter object will be instantiated and called as such:
# obj = Twitter()
# obj.postTweet(userId,tweetId)
# param_2 = obj.getNewsFeed(userId)
# obj.follow(followerId,followeeId)
# obj.unfollow(followerId,followeeId)