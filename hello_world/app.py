import json
import os
import uuid
from decimal import Decimal

import boto3

def decimal_default(obj):
    if isinstance(obj, Decimal):
        return float(obj)
    raise TypeError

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
            'body': json.dumps({'items': result['Items']}, default=decimal_default)
        }

    if method == 'POST' and path == '/items':
        body = json.loads(event.get('body') or '{}', parse_float=Decimal)
        body['id'] = str(uuid.uuid4())
        table.put_item(Item=body)
        return {
            'statusCode': 201,
            'headers': {'Content-Type': 'application/json'},
            'body': json.dumps({'created': body}, default=decimal_default)
        }

    item_id = event.get('pathParameters', {}) and event['pathParameters'].get('id')

    if method == 'PUT' and item_id:
        body = json.loads(event.get('body') or '{}', parse_float=Decimal)
        body['id'] = item_id
        table.put_item(Item=body)
        return {
            'statusCode': 200,
            'headers': {'Content-Type': 'application/json'},
            'body': json.dumps({'updated': body}, default=decimal_default)
        }

    if method == 'DELETE' and item_id:
        table.delete_item(Key={'id': item_id})
        return {
            'statusCode': 200,
            'headers': {'Content-Type': 'application/json'},
            'body': json.dumps({'deleted': item_id})
        }

    return {
        'statusCode': 404,
        'body': json.dumps({'error': 'Not found'})
    }
