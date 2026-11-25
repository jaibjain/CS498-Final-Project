[
    {
        '$match': {
            'user.screen_name': {
                '$eq': 'blcklcfr'
            }
        }
    }, {
        '$graphLookup': {
            'from': 'tweets', 
            'startWith': '$id_str', 
            'connectFromField': 'id_str', 
            'connectToField': 'in_reply_to_status_id_str', 
            'as': 'thread', 
            'depthField': 'depth'
        }
    }, {
        '$unwind': '$thread'
    }, {
        '$group': {
            '_id': '$thread.id_str', 
            'thread': {
                '$first': '$thread'
            }
        }
    }, {
        '$replaceRoot': {
            'newRoot': '$thread'
        }
    }, {
        '$sort': {
            'timestamp_ms': 1
        }
    }, {
        '$project': {
            '_id': 0, 
            'tweet': '$text', 
            'time': '$created_at', 
            'id': '$id_str', 
            'in_reply_to_id': '$in_reply_to_status_id_str', 
            'name': '$user.name', 
            'screen_name': '$user.screen_name'
        }
    }
]