import boto3

import config


LOCAL_DYNAMODB_ACCESS_KEY = "dummy"
LOCAL_DYNAMODB_SECRET_KEY = "dummy"


def get_dynamodb_kwargs():
    """Build boto3 DynamoDB kwargs from config with local DynamoDB fallback."""
    kwargs = {"region_name": getattr(config, "AWS_REGION", "ap-south-1")}

    endpoint_url = getattr(config, "DYNAMODB_ENDPOINT_URL", "").strip()
    if endpoint_url:
        kwargs["endpoint_url"] = endpoint_url

    access_key = getattr(config, "AWS_ACCESS_KEY_ID", "").strip()
    secret_key = getattr(config, "AWS_SECRET_ACCESS_KEY", "").strip()
    session_token = getattr(config, "AWS_SESSION_TOKEN", "").strip()

    if access_key and secret_key:
        kwargs["aws_access_key_id"] = access_key
        kwargs["aws_secret_access_key"] = secret_key
        if session_token:
            kwargs["aws_session_token"] = session_token
    elif endpoint_url:
        # Local DynamoDB accepts dummy credentials.
        kwargs["aws_access_key_id"] = LOCAL_DYNAMODB_ACCESS_KEY
        kwargs["aws_secret_access_key"] = LOCAL_DYNAMODB_SECRET_KEY

    return kwargs


def get_dynamodb_resource():
    return boto3.resource("dynamodb", **get_dynamodb_kwargs())


def get_dynamodb_client():
    return boto3.client("dynamodb", **get_dynamodb_kwargs())


def missing_credentials_message():
    return (
        "DynamoDB credentials are missing. Set AWS_ACCESS_KEY_ID and "
        "AWS_SECRET_ACCESS_KEY in config.py or configure AWS CLI credentials. "
        "If you use local DynamoDB, set DYNAMODB_ENDPOINT_URL."
    )
