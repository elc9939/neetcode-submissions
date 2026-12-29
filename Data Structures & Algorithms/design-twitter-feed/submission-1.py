class Twitter:

    def __init__(self):
        self.posts = {}
        self.followers = {}
        self.time = 0
        # in format userId -> []
        

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.posts.setdefault(userId, []).append([tweetId, self.time])
        self.time += 1
        self.followers.get(userId, {userId})

    def getNewsFeed(self, userId: int) -> List[int]:
        lst = []
        for follower in self.followers.get(userId, {userId}):
            for post in self.posts.get(follower, []):
                lst.append(post)
        lst.sort(key=lambda x:x[1], reverse=True)
        return [lst[i][0] for i in range(min(10, len(lst)))]

    def follow(self, followerId: int, followeeId: int) -> None:
        self.followers.setdefault(followerId, {followerId}).add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.followers.get(followerId, set()).discard(followeeId) 
