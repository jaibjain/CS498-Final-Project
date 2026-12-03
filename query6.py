[
    {
        '$match': {
            'user.verified': True
        }
    }, {
        '$group': {
            '_id': '$user.id', 
            'name': {
                '$first': '$user.name'
            }, 
            'screen_name': {
                '$first': '$user.screen_name'
            }, 
            'total': {
                '$sum': 1
            }, 
            'retweets': {
                '$sum': {
                    '$cond': [
                        {
                            '$ne': [
                                {
                                    '$ifNull': [
                                        '$retweeted_status', None
                                    ]
                                }, None
                            ]
                        }, 1, 0
                    ]
                }
            }, 
            'quoted_tweets': {
                '$sum': {
                    '$cond': [
                        {
                            '$and': [
                                {
                                    '$eq': [
                                        '$is_quote_status', True
                                    ]
                                }, {
                                    '$eq': [
                                        {
                                            '$ifNull': [
                                                '$retweeted_status', None
                                            ]
                                        }, None
                                    ]
                                }
                            ]
                        }, 1, 0
                    ]
                }
            }, 
            'replies': {
                '$sum': {
                    '$cond': [
                        {
                            '$and': [
                                {
                                    '$ne': [
                                        {
                                            '$ifNull': [
                                                '$in_reply_to_status_id', None
                                            ]
                                        }, None
                                    ]
                                }, {
                                    '$eq': [
                                        {
                                            '$ifNull': [
                                                '$retweeted_status', None
                                            ]
                                        }, None
                                    ]
                                }, {
                                    '$ne': [
                                        '$is_quote_status', True
                                    ]
                                }
                            ]
                        }, 1, 0
                    ]
                }
            }
        }
    }, {
        '$project': {
            '_id': 0, 
            'name': 1, 
            'screen_name': 1, 
            'total': 1, 
            'simple_tweets': {
                '$multiply': [
                    {
                        '$divide': [
                            {
                                '$subtract': [
                                    '$total', {
                                        '$add': [
                                            '$retweets', '$quoted_tweets', '$replies'
                                        ]
                                    }
                                ]
                            }, '$total'
                        ]
                    }, 100
                ]
            }, 
            'reply': {
                '$multiply': [
                    {
                        '$divide': [
                            '$replies', '$total'
                        ]
                    }, 100
                ]
            }, 
            'retweet': {
                '$multiply': [
                    {
                        '$divide': [
                            '$retweets', '$total'
                        ]
                    }, 100
                ]
            }, 
            'quoted_tweet': {
                '$multiply': [
                    {
                        '$divide': [
                            '$quoted_tweets', '$total'
                        ]
                    }, 100
                ]
            }
        }
    }
]