from datetime import datetime
from decimal import Decimal

from werkzeug.security import generate_password_hash, check_password_hash
import config
from dynamodb_utils import get_dynamodb_resource


dynamodb = get_dynamodb_resource()
users = dynamodb.Table(config.DYNAMODB_USERS_TABLE)


def serialize_for_dynamodb(value):
    if isinstance(value, datetime):
        return value.isoformat()
    if isinstance(value, float):
        return Decimal(str(value))
    if isinstance(value, list):
        return [serialize_for_dynamodb(item) for item in value]
    if isinstance(value, dict):
        return {key: serialize_for_dynamodb(item) for key, item in value.items()}
    return value


def deserialize_from_dynamodb(value):
    if isinstance(value, Decimal):
        return int(value) if value % 1 == 0 else float(value)
    if isinstance(value, list):
        return [deserialize_from_dynamodb(item) for item in value]
    if isinstance(value, dict):
        return {key: deserialize_from_dynamodb(item) for key, item in value.items()}
    return value


def get_user_by_email(email):
    response = users.get_item(Key={"email": email})
    user = response.get("Item")
    return deserialize_from_dynamodb(user) if user else None

class UserModel:
    @staticmethod
    def create_user(name, email, password):
        """Create a new user with hashed password"""
        if get_user_by_email(email):
            return False  # Email already exists

        hashed_pw = generate_password_hash(password)

        users.put_item(Item=serialize_for_dynamodb({
            "name": name,
            "email": email,
            "password": hashed_pw,
            "created_at": datetime.now().isoformat(),
            "favorite_genres": [],
            "bookings_count": 0
        }))
        return True

    @staticmethod
    def authenticate(email, password):
        """Check if user exists and password matches"""
        user = get_user_by_email(email)
        if user and check_password_hash(user['password'], password):
            return user
        return None

    @staticmethod
    def get_user(email):
        """Retrieve user by email"""
        return get_user_by_email(email)
