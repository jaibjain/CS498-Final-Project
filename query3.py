[
    {
        '$match': {
            'user.id': {
                '$exists': True,
                '$ne': None
            }
        }
    }, {
        '$group': {
            '_id': '$user.id',
            'screen_name': {'$first': '$user.screen_name'},
            'name': {'$first': '$user.name'},
            'tweet_count': {'$sum': 1}
        }
    }, {
        '$sort': {
            'tweet_count': -1
        }
    }, {
        '$limit': 1
    }
]