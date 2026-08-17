import json

def lambda_handler(event, context):
    method = event['httpMethod']
    path = event['path']

    if method == 'GET' and path == '/items':
        return {
            'statusCode': 200,
            'headers': {'Content-Type': 'application/json'},
            'body': json.dumps({'items': ['a', 'b', 'c']})
        }

    return {
        'statusCode': 404,
        'body': json.dumps({'error': 'Not found'})
    }