[
    {
        '$match': {
            'in_reply_to_user_id': {
                '$exists': True, 
                '$ne': None
            }, 
            'user.id': {
                '$ne': None
            }
        }
    }, {
        '$lookup': {
            'from': 'tweets', 
            'localField': 'in_reply_to_user_id', 
            'foreignField': 'user.id', 
            'as': 'B'
        }
    }, {
        '$project': {
            '_id': 0, 
            'reply_user': '$user.id', 
            'head_tweet_user': '$in_reply_to_user_id', 
            'A_name': '$user.name', 
            'A_screen_name': '$user.screen_name', 
            'B_name': {
                '$first': '$B.user.name'
            }, 
            'B_screen_name': {
                '$first': '$B.user.screen_name'
            }, 
            'B_reply_to': '$B.in_reply_to_user_id', 
            'A_and_B_replied': {
                '$and': [
                    {
                        '$in': [
                            '$user.id', '$B.in_reply_to_user_id'
                        ]
                    }, {
                        '$ne': [
                            '$in_reply_to_user_id', '$user.id'
                        ]
                    }
                ]
            }
        }
    }, {
        '$match': {
            'A_and_B_replied': True
        }
    }, {
        '$lookup': {
            'from': 'tweets', 
            'localField': 'reply_user', 
            'foreignField': 'user.id', 
            'as': 'A'
        }
    }, {
        '$unwind': {
            'path': '$A'
        }
    }, {
        '$project': {
            'reply_user': 1, 
            'head_tweet_user': 1, 
            'A_name': 1, 
            'A_screen_name': 1, 
            'B_name': 1, 
            'B_screen_name': 1, 
            'AB_reply_to_C': {
                '$and': [
                    {
                        '$in': [
                            '$A.in_reply_to_user_id', '$B_reply_to'
                        ]
                    }, {
                        '$ne': [
                            '$A.in_reply_to_user_id', None
                        ]
                    }, {
                        '$ne': [
                            '$A.in_reply_to_user_id', '$head_tweet_user'
                        ]
                    }, {
                        '$ne': [
                            '$A.in_reply_to_user_id', '$reply_user'
                        ]
                    }
                ]
            }, 
            'Cid': '$A.in_reply_to_user_id'
        }
    }, {
        '$match': {
            'AB_reply_to_C': True
        }
    }, {
        '$lookup': {
            'from': 'tweets', 
            'localField': 'Cid', 
            'foreignField': 'user.id', 
            'as': 'C'
        }
    }, {
        '$project': {
            'A_name': 1, 
            'A_screen_name': 1, 
            'B_name': 1, 
            'B_screen_name': 1, 
            'Cid': 1, 
            'C_name': {
                '$first': '$C.user.name'
            }, 
            'C_screen_name': {
                '$first': '$C.user.screen_name'
            }, 
            'reply_user': 1, 
            'head_tweet_user': 1, 
            'C_reply_to_AB': {
                '$and': [
                    {
                        '$in': [
                            '$reply_user', '$C.in_reply_to_user_id'
                        ]
                    }, {
                        '$in': [
                            '$head_tweet_user', '$C.in_reply_to_user_id'
                        ]
                    }
                ]
            }
        }
    }, {
        '$match': {
            'C_reply_to_AB': True
        }
    }, {
        '$group': {
            '_id': {
                '$sortArray': {
                    'input': [
                        '$reply_user', '$head_tweet_user', '$Cid'
                    ], 
                    'sortBy': 1
                }
            }, 
            'A': {
                '$first': {
                    'name': '$A_name', 
                    'screen_name': '$A_screen_name'
                }
            }, 
            'B': {
                '$first': {
                    'name': '$B_name', 
                    'screen_name': '$B_screen_name'
                }
            }, 
            'C': {
                '$first': {
                    'name': '$C_name', 
                    'screen_name': '$C_screen_name'
                }
            }
        }
    }, {
        '$project': {
            '_id': 0, 
            'A': 1, 
            'B': 1, 
            'C': 1
        }
    }
]