# AWS DynamoDB configuration
AWS_REGION = "ap-south-1"
DYNAMODB_ENDPOINT_URL = ""

# Optional explicit AWS credentials.
# Leave empty to use default credential chain (environment vars, AWS CLI profile, IAM role).
# For local DynamoDB, you can keep these empty and set DYNAMODB_ENDPOINT_URL.
AWS_ACCESS_KEY_ID = ""
AWS_SECRET_ACCESS_KEY = ""
AWS_SESSION_TOKEN = ""

# DynamoDB table names
DYNAMODB_USERS_TABLE = "movie_magic_users"
DYNAMODB_BOOKINGS_TABLE = "movie_magic_bookings"
DYNAMODB_REVIEWS_TABLE = "movie_magic_reviews"
DYNAMODB_PAYMENTS_TABLE = "movie_magic_payments"
DYNAMODB_MOVIES_TABLE = "movie_magic_movies"

# Email credentials (use AWS SES or Gmail SMTP)
EMAIL_USER = "moviemagic9221@gmail.com"
EMAIL_PASS = "thfl gpwk neef caiz"