[
    {
        '$match': {
            'place.country': {
                '$ne': None
            }
        }
    }, {
        '$group': {
            '_id': '$place.country', 
            'tweet_count': {
                '$sum': 1
            }
        }
    }, {
        '$sort': {
            'tweet_count': -1
        }
    }, {
        '$limit': 1
    }
]