# Simple AWS Python API

Simple App supporting a basic REST API.  App is written in Pyton and hosted on AWS Lambda.

## Instructions

### Install Python, Pip and AWS CLI
 
1. [Install Python3](https://docs.python-guide.org/starting/install3/osx/)
2. Install Pip3 `python3 -m ensurepip --upgrade`
3. Install the AWS CLI `pip3 install awscli --force-reinstall --upgrade`

### Configure the AWS CLI

1. Sign up and create an AWS account
2. Create an IAM user on the AWS console
3. Sign in to the AWS Console as root (just for this setup step)
    1. Go to IAM → Users → Create user
    2. Give it a name (e.g. dev-cli or your name)
    3. Attach permissions — for learning/building, the simplest option is attaching the AdministratorAccess policy directly (fine for a personal/sandbox account; not what you'd do for a production team account)
    4. Finish creating the user
    5. Click into the new user → Security credentials tab → Access keys → Create access key
    6. Choose Command Line Interface (CLI) as the use case
    7. AWS will show you the Access Key ID and Secret Access Key — copy the secret key now, it's only shown once. You can download the .csv it offers as a backup.

4. Configure the AWS CLI `aws configure`
    Complete the configuration as below.  Note that you will need an AWS account if you don't already have one.
    ```
    AWS Access Key ID [None]: get_from_aws_console
    AWS Secret Access Key [None]: get_from_aws_console
    Default region name [None]: eu-west-2
    Default output format [None]: json
    ```
    You can confirm this is working by running `aws sts get-caller-identity`

### Install SAM CLI and Docker

1. [Install SAM CLI](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/install-sam-cli.html)
2. [Install Docker](https://docs.docker.com/desktop/setup/install/mac-install/) and sign in

### Initialise a project

1. `sam init`
2. Chose the following options:
    - "AWS Quick Start Templates"
    - "Python 3.12" (or latest available)
    - "Hello World Example"

### Install libraries for unit tests
    ```
    python3 -m venv venv
    source venv/bin/activate      # on Windows: venv\Scripts\activate
    
    pip install -r tests/requirements.txt
    pip install -r hello_world/requirements.txt
    ```

## Development

### Build and run locally

1. Start DynoDB local 
    ```
    docker run -p 8000:8000 amazon/dynamodb-local -jar DynamoDBLocal.jar -sharedDb
    ```
2. Create the table
    ```
    AWS_ACCESS_KEY_ID=local AWS_SECRET_ACCESS_KEY=local \
    aws dynamodb create-table \
    --table-name local-items \
    --attribute-definitions AttributeName=id,AttributeType=S \
    --key-schema AttributeName=id,KeyType=HASH \
    --billing-mode PAY_PER_REQUEST \
    --region eu-west-2 \
    --endpoint-url http://localhost:8000
    ```
3. Start sam 
    ```
    sam local start-api --env-vars env.json
    ```

### Testing with CURL
- GET request: `curl -s http://127.0.0.1:3000/items | jq`
- POST request
    ```
    curl -X POST http://127.0.0.1:3000/items \
      -H "Content-Type: application/json" \
      -d '{"name": "widget", "price": 9.99}'
    ```
- PUT request
    ```
    curl -X PUT http://localhost:3000/items/{id} \
      -H 'Content-Type: application/json' \
      -d '{"name": "updated item", "price": 12.99}'
    ```
- DELETE request
    ```
    curl -X DELETE http://localhost:3000/items/{id}
    ```

### Deploy

#### First Deploy

```
# Build the Lambda package
sam build --use-container

# Deploy (first time — walks you through prompts)
sam deploy --guided
```

#### Subsequent Deploys
```
sam build --use-container && sam deploy
```


## Links
- [Install Python](https://docs.python-guide.org/starting/install3/osx/)
- [AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html)
- [TODO](http://www.rorydevane.com)

## Technologies Used
- Python
- AWS Lambda
