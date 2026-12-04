[
    {
        '$match': {
            'entities.hashtags.0': {
                '$exists': True
            }
        }
    }, {
        '$unwind': '$entities.hashtags'
    }, {
        '$group': {
            '_id': '$entities.hashtags.text',
            'tweet_count': {'$sum': 1}
        }
    }, {
        '$sort': {
            'tweet_count': -1
        }
    }, {
        '$limit': 100
    }, {
        '$project': {
            '_id': 0,
            'hashtag': '$_id',
            'tweet_count': 1
        }
    }
]