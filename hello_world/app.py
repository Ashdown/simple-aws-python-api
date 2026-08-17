import json
import os
import uuid

import boto3

dynamodb_host = os.environ.get('DYNAMODB_HOST')
dynamodb_port = os.environ.get('DYNAMODB_PORT', '8000')
endpoint_url = f'http://{dynamodb_host}:{dynamodb_port}' if dynamodb_host else None
dynamodb = boto3.resource('dynamodb', endpoint_url=endpoint_url, region_name='eu-west-2')
table = dynamodb.Table(os.environ['TABLE_NAME'])

def lambda_handler(event, context):
    method = event['httpMethod']
    path = event['path']

    if method == 'GET' and path == '/items':
        result = table.scan()
        return {
            'statusCode': 200,
            'headers': {'Content-Type': 'application/json'},
            'body': json.dumps({'items': result['Items']})
        }

    if method == 'POST' and path == '/items':
        body = json.loads(event.get('body') or '{}')
        body['id'] = str(uuid.uuid4())
        table.put_item(Item=body)
        return {
            'statusCode': 201,
            'headers': {'Content-Type': 'application/json'},
            'body': json.dumps({'created': body})
        }

    return {
        'statusCode': 404,
        'body': json.dumps({'error': 'Not found'})
    }
