from flask import Flask, render_template, request, redirect, url_for, session, flash, jsonify, send_file
from flask_mail import Mail, Message
import uuid
from decimal import Decimal
from boto3.dynamodb.conditions import Attr
from botocore.exceptions import NoCredentialsError
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime
import config
from dynamodb_utils import get_dynamodb_resource, missing_credentials_message
import qrcode
from io import BytesIO
import base64
import html
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT

app = Flask(__name__)
app.secret_key = "supersecretkey"

# DynamoDB connection
dynamodb = get_dynamodb_resource()
users = dynamodb.Table(config.DYNAMODB_USERS_TABLE)
bookings = dynamodb.Table(config.DYNAMODB_BOOKINGS_TABLE)
reviews = dynamodb.Table(config.DYNAMODB_REVIEWS_TABLE)
payments = dynamodb.Table(config.DYNAMODB_PAYMENTS_TABLE)
movies_table = dynamodb.Table(config.DYNAMODB_MOVIES_TABLE)


@app.errorhandler(NoCredentialsError)
def handle_no_credentials_error(error):
    app.logger.error("DynamoDB credentials error: %s", error)
    flash(missing_credentials_message(), "error")
    return redirect(url_for('login'))


def serialize_for_dynamodb(value):
    """Convert Python-native values to DynamoDB-compatible values."""
    if isinstance(value, datetime):
        return value.isoformat()
    if isinstance(value, float):
        return Decimal(str(value))
    if isinstance(value, list):
        return [serialize_for_dynamodb(item) for item in value]
    if isinstance(value, dict):
        return {key: serialize_for_dynamodb(item) for key, item in value.items()}
    return value


def serialize_item(item):
    return {key: serialize_for_dynamodb(value) for key, value in item.items()}


def deserialize_from_dynamodb(value):
    """Convert DynamoDB values (Decimal, maps, lists) to Python-native values."""
    if isinstance(value, Decimal):
        return int(value) if value % 1 == 0 else float(value)
    if isinstance(value, list):
        return [deserialize_from_dynamodb(item) for item in value]
    if isinstance(value, dict):
        return {key: deserialize_from_dynamodb(item) for key, item in value.items()}
    return value


def deserialize_item(item):
    if not item:
        return None
    return {key: deserialize_from_dynamodb(value) for key, value in item.items()}


def parse_datetime(value):
    """Parse ISO datetime strings from DynamoDB into datetime objects."""
    if isinstance(value, datetime):
        return value
    if isinstance(value, str):
        try:
            return datetime.fromisoformat(value)
        except ValueError:
            for datetime_format in ("%Y-%m-%d %H:%M:%S.%f", "%Y-%m-%d %H:%M:%S"):
                try:
                    return datetime.strptime(value, datetime_format)
                except ValueError:
                    continue
            return None
    return None


def get_user_by_email(email):
    response = users.get_item(Key={"email": email})
    return deserialize_item(response.get("Item"))


def get_booking_by_id(booking_id):
    response = bookings.get_item(Key={"_id": booking_id})
    return deserialize_item(response.get("Item"))


def get_first_by_field(table, field_name, field_value):
    records = scan_table(table, Attr(field_name).eq(field_value))
    return records[0] if records else None


def scan_table(table, filter_expression=None):
    scan_kwargs = {}
    if filter_expression is not None:
        scan_kwargs["FilterExpression"] = filter_expression

    response = table.scan(**scan_kwargs)
    items = response.get("Items", [])

    while "LastEvaluatedKey" in response:
        scan_kwargs["ExclusiveStartKey"] = response["LastEvaluatedKey"]
        response = table.scan(**scan_kwargs)
        items.extend(response.get("Items", []))

    return [deserialize_item(item) for item in items]

# Email setup
app.config.update(
    MAIL_SERVER='smtp.gmail.com',
    MAIL_PORT=587,
    MAIL_USE_TLS=True,
    MAIL_USERNAME=config.EMAIL_USER,
    MAIL_PASSWORD=config.EMAIL_PASS
)
mail = Mail(app)

districts = {
    "Dindigul": {"theaters": ["PVR Cinemas", "INOX Theater", "Sathyam Cinemas"], "city_code": "DGL"},
    "Erode": {"theaters": ["Fun Cinema", "Escape Cinemas", "Vijay Theater"], "city_code": "ERD"},
    "Chennai": {"theaters": ["Sathyam Cinemas", "Escape Theater", "Devi Theatre"], "city_code": "CHE"},
    "Coimbatore": {"theaters": ["KG Cinemas", "Fun Republic", "SPI Cinemas"], "city_code": "CBE"},
    "Madurai": {"theaters": ["Karpagam Cinema", "Natraj Theater", "Meera Cinemas"], "city_code": "MDU"},
    "Tiruppur": {"theaters": ["Sri Sai Cinema", "Abirami Theater", "Deepam Cinema"], "city_code": "TRP"},
}

# Show times configuration
SHOW_TIMES = ["10:00 AM", "01:30 PM", "05:00 PM", "08:30 PM"]

# Function to fetch movies from DynamoDB
def get_movies_from_db():
    """
    Fetch movies from DynamoDB table.
    """
    try:
        movies = scan_table(movies_table)
        movie_list = []
        
        for movie in movies:
            movie_dict = {
                "title": movie.get('title'),
                "year": movie.get('year'),
                "genre": movie.get('genre'),
                "rating": movie.get('rating'),
                "description": movie.get('description'),
                "duration": movie.get('duration'),
                "language": movie.get('language'),
                "image": movie.get('image'),
                "showTimes": SHOW_TIMES
            }
            movie_list.append(movie_dict)
        
        return movie_list if movie_list else []
    except Exception as e:
        print(f"Error fetching movies from database: {e}")
        return []

# Cache movies list
movie_list = []

# Price configuration
PRICES = {
    "standard": 150,
    "premium": 250,
    "recliner": 350
}


def seat_sort_key(seat_code):
    """Sort seat numbers naturally (A1, A2, B1...)."""
    seat_text = str(seat_code).strip().upper()
    row_part = ''.join(char for char in seat_text if char.isalpha())
    col_part = ''.join(char for char in seat_text if char.isdigit())
    return (row_part, int(col_part) if col_part.isdigit() else 0, seat_text)


def normalize_seat_numbers(raw_seat_data):
    """Normalize seat input from form or database into a unique sorted list."""
    if isinstance(raw_seat_data, str):
        candidate_seats = raw_seat_data.split(',')
    elif isinstance(raw_seat_data, list):
        candidate_seats = raw_seat_data
    else:
        candidate_seats = []

    cleaned = []
    for seat in candidate_seats:
        seat_text = str(seat).strip().upper()
        if seat_text and seat_text not in cleaned:
            cleaned.append(seat_text)

    return sorted(cleaned, key=seat_sort_key)


def get_seat_numbers_display(booking):
    """Return a normalized seat list and user-friendly seat display text."""
    normalized_seats = normalize_seat_numbers(booking.get('seat_numbers', []))
    if normalized_seats:
        return normalized_seats, ', '.join(normalized_seats)

    ticket_count = int(booking.get('seats', 0) or 0)
    if ticket_count > 0:
        return [], f"Not assigned ({ticket_count} ticket{'s' if ticket_count != 1 else ''})"

    return [], "Not assigned"

@app.route('/')
def index():
    if 'user' in session:
        return redirect(url_for('movies'))
    return redirect(url_for('login'))

@app.route('/signup', methods=['GET','POST'])
def signup():
    """Display sign-up form and handle new account creation."""
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        password = generate_password_hash(request.form['password'])
        if get_user_by_email(email):
            flash("Email already exists. Please log in.", "error")
            return redirect(url_for('login'))

        users.put_item(Item=serialize_item({
            "name": name,
            "email": email,
            "password": password,
            "created_at": datetime.now(),
            "favorite_genres": [],
            "bookings_count": 0
        }))
        flash("Account created successfully! Please login.", "success")
        return redirect(url_for('login'))
    return render_template('signup.html')

@app.route('/login', methods=['GET','POST'])
def login():
    """Authenticate user and redirect to movies list on success."""
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        user = get_user_by_email(email)
        if user and check_password_hash(user['password'], password):
            session['user'] = user['email']
            session['name'] = user['name']
            flash(f"Welcome back, {user['name']}!", "success")
            return redirect(url_for('movies'))
        flash("Invalid email or password", "error")
    return render_template('login.html')

@app.route('/movies')
def movies():
    """Display a list of available movies for logged-in users."""
    if 'user' not in session:
        return redirect(url_for('login'))
    
    # Fetch movies from database
    all_movies = get_movies_from_db()
    search_query = request.args.get('search', '')
    
    if search_query:
        filtered_movies = [m for m in all_movies if search_query.lower() in m['title'].lower() or search_query.lower() in m['genre'].lower()]
    else:
        filtered_movies = all_movies
    
    return render_template('movies.html', movies=filtered_movies, search_query=search_query)

@app.route('/movie/<movie_title>')
def movie_detail(movie_title):
    """Show detailed information about a specific movie."""
    if 'user' not in session:
        return redirect(url_for('login'))
    
    # Fetch movies from database
    all_movies = get_movies_from_db()
    movie = next((m for m in all_movies if m['title'] == movie_title), None)
    if not movie:
        flash("Movie not found", "error")
        return redirect(url_for('movies'))
    
    # Get reviews for this movie
    movie_reviews = scan_table(reviews, Attr("movie_title").eq(movie_title))
    for review in movie_reviews:
        review_datetime = parse_datetime(review.get('created_at'))
        review['created_at'] = review_datetime

    avg_rating = (
        sum(float(r.get('rating', 0) or 0) for r in movie_reviews) / len(movie_reviews)
        if movie_reviews
        else float(movie.get('rating', 0) or 0)
    )
    
    return render_template('movie_detail.html', movie=movie, reviews=movie_reviews, avg_rating=avg_rating)

@app.route('/booking/<movie_title>', methods=['GET', 'POST'])
def booking_page(movie_title):
    """Show booking options for the selected movie."""
    if 'user' not in session:
        return redirect(url_for('login'))

    # Fetch movies from database
    all_movies = get_movies_from_db()
    movie = next((m for m in all_movies if m['title'] == movie_title), None)
    if not movie:
        flash("Selected movie was not found.", "error")
        return redirect(url_for('movies'))

    return render_template('booking.html', movie=movie, districts=districts, prices=PRICES)

@app.route('/booking', methods=['POST'])
def booking():
    if 'user' not in session:
        return redirect(url_for('login'))

    movie_title = request.form.get('movie_title')
    district = request.form['district']
    theater = request.form['theater']
    show_time = request.form.get('show_time', 'N/A')
    seats = request.form.get('seats', '1')
    seat_type = request.form.get('seat_type', 'standard')
    selected_seat_ids = request.form.get('selected_seat_ids', '')
    user_email = session['user']
    user_name = session.get('name', 'User')
    
    # Parse and normalize selected seat numbers.
    seat_numbers = normalize_seat_numbers(selected_seat_ids)

    if not movie_title:
        flash("Movie selection is missing. Please book again.", "error")
        return redirect(url_for('movies'))

    if not seat_numbers:
        flash("Please select at least one seat before confirming booking.", "error")
        return redirect(url_for('booking_page', movie_title=movie_title))

    seats_count = len(seat_numbers)
    
    # Calculate booking amount
    price = PRICES.get(seat_type, PRICES['standard'])
    total_amount = price * seats_count
    
    booking_id = str(uuid.uuid4())

    booking_data = {
        "_id": booking_id,
        "email": user_email,
        "name": user_name,
        "movie_title": movie_title,
        "district": district,
        "theater": theater,
        "show_time": show_time,
        "seats": seats_count,
        "seat_numbers": seat_numbers,
        "seat_type": seat_type,
        "total_amount": total_amount,
        "booking_date": datetime.now(),
        "status": "pending_payment"
    }

    bookings.put_item(Item=serialize_item(booking_data))
    
    # Redirect to payment
    return redirect(url_for('payment', booking_id=booking_id))

@app.route('/payment/<booking_id>')
def payment(booking_id):
    """Display payment page with UPI options."""
    if 'user' not in session:
        return redirect(url_for('login'))
    
    try:
        booking = get_booking_by_id(booking_id)
        if not booking:
            flash("Booking not found", "error")
            return redirect(url_for('movies'))
        
        # Generate UPI QR Code
        upi_id = "moviemagic@upi"  # Your UPI ID
        upi_string = f"upi://pay?pa={upi_id}&pn=MovieMagic&am={booking['total_amount']}&tn=Movie%20Booking"
        
        qr = qrcode.QRCode(version=1, box_size=10, border=5)
        qr.add_data(upi_string)
        qr.make(fit=True)
        
        img = qr.make_image(fill_color="black", back_color="white")
        img_io = BytesIO()
        img.save(img_io, 'PNG')
        img_io.seek(0)
        qr_code_base64 = base64.b64encode(img_io.getvalue()).decode()
        
        return render_template('payment.html', 
                             booking=booking, 
                             booking_id=booking_id,
                             qr_code=qr_code_base64,
                             upi_id=upi_id)
    except Exception as e:
        flash(f"Error loading payment: {str(e)}", "error")
        return redirect(url_for('movies'))

@app.route('/process_payment/<booking_id>', methods=['POST'])
def process_payment(booking_id):
    """Process payment and confirm booking."""
    if 'user' not in session:
        return redirect(url_for('login'))
    
    try:
        booking = get_booking_by_id(booking_id)
        if not booking:
            flash("Booking not found", "error")
            return redirect(url_for('movies'))
        
        payment_method = request.form.get('payment_method', 'upi_qr')
        payment_timestamp = datetime.now()
        transaction_id = request.form.get('transaction_id', '').strip() or f"TXN{int(payment_timestamp.timestamp())}"
        
        # Create payment record
        payment_data = {
            "_id": str(uuid.uuid4()),
            "booking_id": booking_id,
            "email": session['user'],
            "amount": booking['total_amount'],
            "payment_method": payment_method,
            "transaction_id": transaction_id,
            "status": "completed",
            "payment_date": payment_timestamp
        }
        
        payments.put_item(Item=serialize_item(payment_data))
        
        # Update booking status to confirmed
        bookings.update_item(
            Key={"_id": booking_id},
            UpdateExpression="SET #booking_status = :status",
            ExpressionAttributeNames={"#booking_status": "status"},
            ExpressionAttributeValues={":status": "confirmed"}
        )
        
        # Update user booking count
        users.update_item(
            Key={"email": session['user']},
            UpdateExpression="ADD bookings_count :increment",
            ExpressionAttributeValues={":increment": 1}
        )
        
        # Send confirmation email
        try:
            msg = Message(
                "Payment Confirmed - Movie Magic E-Ticket",
                sender=config.EMAIL_USER,
                recipients=[session['user']]
            )

            seat_numbers, seat_numbers_str = get_seat_numbers_display(booking)
            seat_badges_html = "".join(
                f"<span style=\"display:inline-block;padding:8px 14px;margin:4px;border-radius:18px;background:#0ea5e9;color:#ffffff;font-weight:700;font-size:13px;letter-spacing:0.4px;\">{html.escape(seat)}</span>"
                for seat in seat_numbers
            ) if seat_numbers else "<span style=\"font-size:13px;color:#475569;\">Seat numbers are not assigned in this booking.</span>"

            ticket_download_url = url_for('download_ticket', booking_id=booking_id, _external=True)

            safe_movie = html.escape(str(booking.get('movie_title', 'N/A')))
            safe_theater = html.escape(str(booking.get('theater', 'N/A')))
            safe_district = html.escape(str(booking.get('district', 'N/A')))
            safe_show_time = html.escape(str(booking.get('show_time', 'N/A')))
            safe_payment_method = html.escape(payment_method.replace('_', ' ').title())
            safe_transaction_id = html.escape(str(transaction_id))
            safe_booking_id = html.escape(str(booking_id))
            safe_seat_type = html.escape(str(booking.get('seat_type', 'standard')).title())

            msg.html = f"""
                        <div style="margin:0;padding:24px;background:#eef2ff;font-family:Arial,Helvetica,sans-serif;color:#0f172a;">
                            <table role="presentation" width="100%" cellspacing="0" cellpadding="0" style="max-width:680px;margin:0 auto;background:#ffffff;border-radius:14px;overflow:hidden;border:1px solid #dbeafe;">
                                <tr>
                                    <td style="padding:22px 24px;background:linear-gradient(135deg,#1e3a8a,#0ea5e9);color:#ffffff;">
                                        <div style="font-size:22px;font-weight:800;letter-spacing:0.4px;">Movie Magic</div>
                                        <div style="margin-top:4px;font-size:14px;opacity:0.95;">Your payment is confirmed and your e-ticket is ready.</div>
                                    </td>
                                </tr>
                                <tr>
                                    <td style="padding:22px 24px;">
                                        <div style="margin-bottom:14px;font-size:18px;font-weight:700;color:#0f172a;">Booking Details</div>
                                        <table role="presentation" width="100%" cellspacing="0" cellpadding="0" style="border-collapse:collapse;font-size:14px;">
                                            <tr><td style="padding:8px 0;color:#475569;width:40%;">Booking ID</td><td style="padding:8px 0;font-weight:700;">{safe_booking_id}</td></tr>
                                            <tr><td style="padding:8px 0;color:#475569;">Movie</td><td style="padding:8px 0;font-weight:700;">{safe_movie}</td></tr>
                                            <tr><td style="padding:8px 0;color:#475569;">Theater</td><td style="padding:8px 0;font-weight:700;">{safe_theater}, {safe_district}</td></tr>
                                            <tr><td style="padding:8px 0;color:#475569;">Show Time</td><td style="padding:8px 0;font-weight:700;">{safe_show_time}</td></tr>
                                            <tr><td style="padding:8px 0;color:#475569;">Tickets</td><td style="padding:8px 0;font-weight:700;">{booking['seats']} x {safe_seat_type}</td></tr>
                                            <tr><td style="padding:8px 0;color:#475569;">Total Paid</td><td style="padding:8px 0;font-weight:800;color:#047857;">Rs. {booking['total_amount']}</td></tr>
                                        </table>
                                    </td>
                                </tr>
                                <tr>
                                    <td style="padding:0 24px 20px 24px;">
                                        <div style="border:1px solid #bae6fd;background:#f0f9ff;border-radius:12px;padding:14px;">
                                            <div style="font-size:13px;color:#0c4a6e;text-transform:uppercase;letter-spacing:0.8px;font-weight:800;margin-bottom:8px;">Your Seat Numbers</div>
                                            <div>{seat_badges_html}</div>
                                            <div style="margin-top:8px;font-size:13px;color:#334155;"><strong>Seat List:</strong> {html.escape(seat_numbers_str)}</div>
                                        </div>
                                    </td>
                                </tr>
                                <tr>
                                    <td style="padding:0 24px 20px 24px;">
                                        <div style="border:1px solid #e2e8f0;border-radius:12px;padding:14px;background:#f8fafc;">
                                            <div style="font-size:13px;color:#475569;text-transform:uppercase;letter-spacing:0.8px;font-weight:800;margin-bottom:8px;">Payment Details</div>
                                            <div style="font-size:14px;line-height:1.7;">
                                                <div><strong>Method:</strong> {safe_payment_method}</div>
                                                <div><strong>Transaction ID:</strong> {safe_transaction_id}</div>
                                                <div><strong>Paid On:</strong> {payment_timestamp.strftime('%d %b %Y, %I:%M %p')}</div>
                                            </div>
                                        </div>
                                    </td>
                                </tr>
                                <tr>
                                    <td style="padding:0 24px 24px 24px;">
                                        <a href="{ticket_download_url}" style="display:inline-block;padding:12px 20px;border-radius:10px;background:#0ea5e9;color:#ffffff;text-decoration:none;font-size:14px;font-weight:700;">Download E-Ticket</a>
                                        <div style="margin-top:10px;font-size:13px;color:#475569;">Please arrive 15-20 minutes before show time and carry a valid ID proof.</div>
                                    </td>
                                </tr>
                            </table>
                        </div>
            """
            mail.send(msg)
        except Exception as e:
            print(f"Email error: {e}")
        
        return redirect(url_for('confirmation_page', booking_id=booking_id))
    except Exception as e:
        flash(f"Payment processing error: {str(e)}", "error")
        return redirect(url_for('payment', booking_id=booking_id))

@app.route('/confirmation/<booking_id>')
def confirmation_page(booking_id):
    """Display booking confirmation."""
    if 'user' not in session:
        return redirect(url_for('login'))
    
    try:
        booking = get_booking_by_id(booking_id)
        payment = get_first_by_field(payments, "booking_id", booking_id)
        
        if not booking:
            flash("Booking not found", "error")
            return redirect(url_for('movies'))

        if payment:
            payment_datetime = parse_datetime(payment.get('payment_date'))
            payment['payment_date'] = payment_datetime or datetime.now()

        seat_numbers, seat_numbers_str = get_seat_numbers_display(booking)
        
        return render_template('confirmation.html', 
                             booking=booking,
                             payment=payment,
                             booking_id=booking_id,
                             seat_numbers=seat_numbers,
                             seat_numbers_str=seat_numbers_str)
    except Exception as e:
        flash(f"Error loading confirmation: {str(e)}", "error")
        return redirect(url_for('movies'))

@app.route('/profile')
def profile():
    """Show user profile and booking history."""
    if 'user' not in session:
        return redirect(url_for('login'))
    
    user = get_user_by_email(session['user'])

    if user:
        user_created_at = parse_datetime(user.get('created_at'))
        user['created_at'] = user_created_at

    user_bookings = scan_table(bookings, Attr("email").eq(session['user']))
    user_bookings.sort(
        key=lambda booking: parse_datetime(booking.get('booking_date')) or datetime.min,
        reverse=True
    )
    user_bookings = user_bookings[:10]
    for booking in user_bookings:
        booking_datetime = parse_datetime(booking.get('booking_date'))
        booking['booking_date'] = booking_datetime

    user_payments = scan_table(payments, Attr("email").eq(session['user']))
    user_payments.sort(
        key=lambda payment: parse_datetime(payment.get('payment_date')) or datetime.min,
        reverse=True
    )
    user_payments = user_payments[:10]
    for payment in user_payments:
        payment_datetime = parse_datetime(payment.get('payment_date'))
        payment['payment_date'] = payment_datetime or datetime.now()
    
    return render_template('profile.html', user=user, bookings=user_bookings, payments=user_payments)

@app.route('/review/<movie_title>', methods=['POST'])
def add_review(movie_title):
    """Add a review for a movie."""
    if 'user' not in session:
        return jsonify({"error": "Not logged in"}), 401
    
    rating = int(request.form.get('rating', 5))
    comment = request.form.get('comment', '')
    
    reviews.put_item(Item=serialize_item({
        "_id": str(uuid.uuid4()),
        "movie_title": movie_title,
        "user_email": session['user'],
        "user_name": session.get('name', 'Anonymous'),
        "rating": rating,
        "comment": comment,
        "created_at": datetime.now()
    }))
    
    flash("Review added successfully!", "success")
    return redirect(url_for('movie_detail', movie_title=movie_title))

@app.route('/api/theaters/<district>')
def get_theaters(district):
    """API endpoint to get theaters for a district."""
    if district in districts:
        return jsonify({"theaters": districts[district]["theaters"]})
    return jsonify({"theaters": []})

@app.route('/download_ticket/<booking_id>')
def download_ticket(booking_id):
    """Generate and download a styled PDF ticket for the booking."""
    if 'user' not in session:
        return redirect(url_for('login'))
    
    try:
        booking = get_booking_by_id(booking_id)
        payment = get_first_by_field(payments, "booking_id", booking_id)
        
        if not booking:
            flash("Booking not found", "error")
            return redirect(url_for('movies'))

        if booking.get('email') != session['user']:
            flash("You can only download your own ticket.", "error")
            return redirect(url_for('movies'))

        seat_numbers, seat_numbers_str = get_seat_numbers_display(booking)
        per_ticket_price = int(booking['total_amount'] / booking['seats']) if booking.get('seats') else booking['total_amount']
        booking_date = parse_datetime(booking.get('booking_date'))
        booking_date_text = booking_date.strftime('%d %b %Y') if isinstance(booking_date, datetime) else 'N/A'
        payment_method = payment['payment_method'].replace('_', ' ').title() if payment else 'Pending'
        transaction_id = payment.get('transaction_id', 'Pending') if payment else 'Pending'
        payment_date = parse_datetime(payment.get('payment_date')) if payment else None
        payment_date_text = (
            payment_date.strftime('%d %b %Y, %I:%M %p')
            if payment_date
            else 'Pending'
        )
        
        # Create PDF in memory
        pdf_file = BytesIO()
        doc = SimpleDocTemplate(
            pdf_file,
            pagesize=letter,
            topMargin=0.45 * inch,
            bottomMargin=0.45 * inch,
            leftMargin=0.45 * inch,
            rightMargin=0.45 * inch
        )
        
        # Container for PDF elements
        elements = []
        
        # Styles
        styles = getSampleStyleSheet()
        brand_style = ParagraphStyle(
            'BrandStyle',
            parent=styles['Heading1'],
            fontSize=18,
            textColor=colors.white,
            fontName='Helvetica-Bold',
            leading=20
        )
        status_style = ParagraphStyle(
            'StatusStyle',
            parent=styles['Normal'],
            fontSize=11,
            textColor=colors.HexColor('#065f46'),
            fontName='Helvetica-Bold',
            alignment=TA_CENTER
        )
        movie_title_style = ParagraphStyle(
            'MovieTitleStyle',
            parent=styles['Heading2'],
            fontSize=20,
            textColor=colors.HexColor('#0f172a'),
            fontName='Helvetica-Bold',
            leading=24,
            alignment=TA_LEFT
        )
        meta_style = ParagraphStyle(
            'MetaStyle',
            parent=styles['Normal'],
            fontSize=9,
            textColor=colors.HexColor('#475569')
        )
        label_style = ParagraphStyle(
            'LabelStyle',
            parent=styles['Normal'],
            fontSize=9,
            textColor=colors.HexColor('#334155'),
            fontName='Helvetica-Bold'
        )
        value_style = ParagraphStyle(
            'ValueStyle',
            parent=styles['Normal'],
            fontSize=10,
            textColor=colors.HexColor('#0f172a')
        )
        code_style = ParagraphStyle(
            'CodeStyle',
            parent=styles['Normal'],
            fontSize=10,
            textColor=colors.HexColor('#0369a1'),
            fontName='Courier-Bold'
        )
        amount_style = ParagraphStyle(
            'AmountStyle',
            parent=styles['Normal'],
            fontSize=11,
            textColor=colors.HexColor('#047857'),
            fontName='Helvetica-Bold'
        )
        section_heading_style = ParagraphStyle(
            'SectionHeadingStyle',
            parent=styles['Heading3'],
            fontSize=12,
            textColor=colors.HexColor('#1d4ed8'),
            fontName='Helvetica-Bold'
        )
        seat_heading_style = ParagraphStyle(
            'SeatHeadingStyle',
            parent=styles['Normal'],
            fontSize=10,
            textColor=colors.white,
            fontName='Helvetica-Bold',
            alignment=TA_CENTER
        )
        seat_value_style = ParagraphStyle(
            'SeatValueStyle',
            parent=styles['Normal'],
            fontSize=16,
            textColor=colors.HexColor('#ecfeff'),
            fontName='Helvetica-Bold',
            alignment=TA_CENTER,
            leading=18
        )
        note_style = ParagraphStyle(
            'NoteStyle',
            parent=styles['Normal'],
            fontSize=9,
            textColor=colors.HexColor('#334155'),
            leading=13
        )
        footer_style = ParagraphStyle(
            'FooterStyle',
            parent=styles['Normal'],
            fontSize=8,
            textColor=colors.HexColor('#64748b'),
            alignment=TA_CENTER,
            leading=11
        )

        # Top ticket bar
        header_table = Table(
            [[Paragraph("MOVIE MAGIC E-TICKET", brand_style), Paragraph("CONFIRMED", status_style)]],
            colWidths=[5.6 * inch, 1.6 * inch]
        )
        header_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (0, 0), colors.HexColor('#0f172a')),
            ('BACKGROUND', (1, 0), (1, 0), colors.HexColor('#dcfce7')),
            ('BOX', (0, 0), (-1, -1), 1, colors.HexColor('#1e293b')),
            ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
            ('ALIGN', (1, 0), (1, 0), 'CENTER'),
            ('LEFTPADDING', (0, 0), (-1, -1), 12),
            ('RIGHTPADDING', (0, 0), (-1, -1), 12),
            ('TOPPADDING', (0, 0), (-1, -1), 10),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 10)
        ]))
        elements.append(header_table)
        elements.append(Spacer(1, 0.18 * inch))

        # Movie title and metadata
        safe_movie_name = html.escape(str(booking.get('movie_title', 'N/A')))
        elements.append(Paragraph(safe_movie_name, movie_title_style))
        elements.append(
            Paragraph(
                f"Booking ID: <b>{html.escape(booking_id)}</b> | Show Date: <b>{booking_date_text}</b>",
                meta_style
            )
        )
        elements.append(Spacer(1, 0.16 * inch))

        # Core ticket information grid
        details_data = [
            [
                Paragraph('Booking ID', label_style),
                Paragraph(html.escape(booking_id), code_style),
                Paragraph('Show Time', label_style),
                Paragraph(html.escape(str(booking.get('show_time', 'N/A'))), value_style)
            ],
            [
                Paragraph('Theater', label_style),
                Paragraph(html.escape(str(booking.get('theater', 'N/A'))), value_style),
                Paragraph('District', label_style),
                Paragraph(html.escape(str(booking.get('district', 'N/A'))), value_style)
            ],
            [
                Paragraph('Seat Type', label_style),
                Paragraph(html.escape(str(booking.get('seat_type', 'standard')).title()), value_style),
                Paragraph('Tickets', label_style),
                Paragraph(str(booking.get('seats', 0)), value_style)
            ],
            [
                Paragraph('Price Per Ticket', label_style),
                Paragraph(f"Rs. {per_ticket_price}", value_style),
                Paragraph('Total Paid', label_style),
                Paragraph(f"Rs. {booking.get('total_amount', 0)}", amount_style)
            ]
        ]

        details_table = Table(details_data, colWidths=[1.25 * inch, 2.35 * inch, 1.25 * inch, 2.35 * inch])
        details_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#f8fafc')),
            ('ROWBACKGROUNDS', (0, 0), (-1, -1), [colors.HexColor('#f8fafc'), colors.HexColor('#f1f5f9')]),
            ('BOX', (0, 0), (-1, -1), 1, colors.HexColor('#cbd5e1')),
            ('INNERGRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#dbeafe')),
            ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
            ('LEFTPADDING', (0, 0), (-1, -1), 8),
            ('RIGHTPADDING', (0, 0), (-1, -1), 8),
            ('TOPPADDING', (0, 0), (-1, -1), 7),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 7)
        ]))
        elements.append(details_table)
        elements.append(Spacer(1, 0.16 * inch))

        # Seat spotlight
        seat_table = Table(
            [
                [Paragraph('YOUR SEAT NUMBERS', seat_heading_style)],
                [Paragraph(html.escape(seat_numbers_str), seat_value_style)]
            ],
            colWidths=[7.2 * inch]
        )
        seat_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (0, 0), colors.HexColor('#0369a1')),
            ('BACKGROUND', (0, 1), (0, 1), colors.HexColor('#0ea5e9')),
            ('BOX', (0, 0), (-1, -1), 1, colors.HexColor('#075985')),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
            ('TOPPADDING', (0, 0), (-1, -1), 10),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 10)
        ]))
        elements.append(seat_table)
        elements.append(Spacer(1, 0.16 * inch))

        # Payment summary block
        elements.append(Paragraph('PAYMENT SUMMARY', section_heading_style))
        payment_table = Table(
            [
                [Paragraph('Method', label_style), Paragraph(html.escape(payment_method), value_style)],
                [Paragraph('Transaction ID', label_style), Paragraph(html.escape(str(transaction_id)), code_style)],
                [Paragraph('Payment Date', label_style), Paragraph(payment_date_text, value_style)]
            ],
            colWidths=[2.0 * inch, 5.2 * inch]
        )
        payment_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, -1), colors.white),
            ('BOX', (0, 0), (-1, -1), 1, colors.HexColor('#cbd5e1')),
            ('INNERGRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#e2e8f0')),
            ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
            ('LEFTPADDING', (0, 0), (-1, -1), 8),
            ('RIGHTPADDING', (0, 0), (-1, -1), 8),
            ('TOPPADDING', (0, 0), (-1, -1), 7),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 7)
        ]))
        elements.append(payment_table)
        elements.append(Spacer(1, 0.16 * inch))

        # Ticket QR block for gate scan
        qr_payload = "\n".join([
            "MOVIE MAGIC TICKET",
            f"Booking ID: {booking_id}",
            f"Movie: {booking.get('movie_title', 'N/A')}",
            f"Show Time: {booking.get('show_time', 'N/A')}",
            f"Seats: {', '.join(seat_numbers) if seat_numbers else 'Not assigned'}",
            f"Amount: Rs. {booking.get('total_amount', 0)}"
        ])
        ticket_qr = qrcode.QRCode(version=1, box_size=6, border=1)
        ticket_qr.add_data(qr_payload)
        ticket_qr.make(fit=True)
        ticket_qr_image = ticket_qr.make_image(fill_color='black', back_color='white')
        ticket_qr_buffer = BytesIO()
        ticket_qr_image.save(ticket_qr_buffer, format='PNG')
        ticket_qr_buffer.seek(0)

        qr_panel = Table(
            [[
                Image(ticket_qr_buffer, width=1.45 * inch, height=1.45 * inch),
                Paragraph(
                    "Scan this QR code at the theater entry for quick verification.<br/>"
                    "Please carry this e-ticket and a valid government ID proof.",
                    note_style
                )
            ]],
            colWidths=[1.7 * inch, 5.5 * inch]
        )
        qr_panel.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#f0f9ff')),
            ('BOX', (0, 0), (-1, -1), 1, colors.HexColor('#bae6fd')),
            ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
            ('LEFTPADDING', (0, 0), (-1, -1), 10),
            ('RIGHTPADDING', (0, 0), (-1, -1), 10),
            ('TOPPADDING', (0, 0), (-1, -1), 8),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 8)
        ]))
        elements.append(qr_panel)
        elements.append(Spacer(1, 0.14 * inch))

        # Footer notes
        elements.append(
            Paragraph(
                "Arrive at least 15 minutes before show time. Entry is subject to theater security policies.",
                footer_style
            )
        )
        elements.append(
            Paragraph(
                "Thank you for booking with Movie Magic. Enjoy your show.",
                footer_style
            )
        )
        
        # Build PDF
        doc.build(elements)
        pdf_file.seek(0)
        
        # Return PDF as download
        return send_file(
            pdf_file,
            mimetype='application/pdf',
            as_attachment=True,
            download_name=f'MovieMagic_Ticket_{booking_id}.pdf'
        )
    
    except Exception as e:
        flash(f"Error generating ticket: {str(e)}", "error")
        return redirect(url_for('confirmation_page', booking_id=booking_id))

@app.route('/logout')
def logout():
    """Clear the user session and redirect to login."""
    session.clear()
    flash("Logged out successfully!", "success")
    return redirect(url_for('login'))


if __name__ == '__main__':
    app.run(debug=True)
