# In-memory storage
users = {}        # email -> user_data (including password)
followers = {}    # user_id -> set of followers
following = {}    # user_id -> set of following
