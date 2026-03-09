"""
Script to populate the DynamoDB movies table with 20 movies.
"""
from decimal import Decimal

import config
from dynamodb_utils import get_dynamodb_resource

# DynamoDB connection
dynamodb = get_dynamodb_resource()
movies_table = dynamodb.Table(config.DYNAMODB_MOVIES_TABLE)


def serialize_for_dynamodb(value):
    if isinstance(value, float):
        return Decimal(str(value))
    if isinstance(value, list):
        return [serialize_for_dynamodb(item) for item in value]
    if isinstance(value, dict):
        return {key: serialize_for_dynamodb(item) for key, item in value.items()}
    return value

# 20 Popular Movies Data
movies_data = [
    {
        "title": "The Shawshank Redemption",
        "year": "1994",
        "genre": "Drama",
        "rating": 9.3,
        "description": "Two imprisoned men bond over a number of years, finding solace and eventual redemption through acts of common decency.",
        "duration": "142 min",
        "language": "EN",
        "image": "https://m.media-amazon.com/images/M/MV5BNDE3ODcxYzMtY2YzZC00NmNlLWJiNDMtZDViZWM2MzIxZDYwXkEyXkFqcGdeQXVyNjAwNDUxODI@._V1_SX300.jpg"
    },
    {
        "title": "The Godfather",
        "year": "1972",
        "genre": "Crime/Drama",
        "rating": 9.2,
        "description": "The aging patriarch of an organized crime dynasty transfers control of his clandestine empire to his reluctant son.",
        "duration": "175 min",
        "language": "EN",
        "image": "https://m.media-amazon.com/images/M/MV5BM2MyNjYxNmUtYTAwNi00MTYxLWJmNWYtYzZlODY3ZTk3OTFlXkEyXkFqcGdeQXVyNzkwMjQ5NzM@._V1_SX300.jpg"
    },
    {
        "title": "The Dark Knight",
        "year": "2008",
        "genre": "Action/Crime/Drama",
        "rating": 9.0,
        "description": "When the menace known as the Joker wreaks havoc and chaos on the people of Gotham, Batman must accept one of the greatest psychological and physical tests.",
        "duration": "152 min",
        "language": "EN",
        "image": "https://m.media-amazon.com/images/M/MV5BMTMxNTMwODM0NF5BMl5BanBnXkFtZTcwODAyMTk2Mw@@._V1_SX300.jpg"
    },
    {
        "title": "Pulp Fiction",
        "year": "1994",
        "genre": "Crime/Drama",
        "rating": 8.9,
        "description": "The lives of two mob hitmen, a boxer, a gangster and his wife intertwine in four tales of violence and redemption.",
        "duration": "154 min",
        "language": "EN",
        "image": "https://m.media-amazon.com/images/M/MV5BNGNhMDIzZTUtNTBlZi00MTRlLWFjM2ItYzViMjE3YzI5MjljXkEyXkFqcGdeQXVyNzkwMjQ5NzM@._V1_SX300.jpg"
    },
    {
        "title": "Inception",
        "year": "2010",
        "genre": "Action/Sci-Fi/Thriller",
        "rating": 8.8,
        "description": "A thief who steals corporate secrets through the use of dream-sharing technology is given the inverse task of planting an idea into the mind of a CEO.",
        "duration": "148 min",
        "language": "EN",
        "image": "https://m.media-amazon.com/images/M/MV5BMjAxMzY3NjcxNF5BMl5BanBnXkFtZTcwNTI5OTM0Mw@@._V1_SX300.jpg"
    },
    {
        "title": "Forrest Gump",
        "year": "1994",
        "genre": "Drama/Romance",
        "rating": 8.8,
        "description": "The presidencies of Kennedy and Johnson, the Vietnam War, and other historical events unfold from the perspective of an Alabama man with an IQ of 75.",
        "duration": "142 min",
        "language": "EN",
        "image": "https://m.media-amazon.com/images/M/MV5BNWIwODRlZTUtY2U3ZS00Yzg1LWJhNzYtMmZiYmEyNmU1NjMzXkEyXkFqcGdeQXVyMTQxNzMzNDI@._V1_SX300.jpg"
    },
    {
        "title": "The Matrix",
        "year": "1999",
        "genre": "Action/Sci-Fi",
        "rating": 8.7,
        "description": "A computer hacker learns from mysterious rebels about the true nature of his reality and his role in the war against its controllers.",
        "duration": "136 min",
        "language": "EN",
        "image": "https://m.media-amazon.com/images/M/MV5BNzQzOTk3OTAtNDQ0Zi00ZTVkLWI0MTEtMDllZjNkYzNjNTc4L2ltYWdlXkEyXkFqcGdeQXVyNjU0OTQ0OTY@._V1_SX300.jpg"
    },
    {
        "title": "Interstellar",
        "year": "2014",
        "genre": "Adventure/Drama/Sci-Fi",
        "rating": 8.6,
        "description": "A team of explorers travel through a wormhole in space in an attempt to ensure humanity's survival.",
        "duration": "169 min",
        "language": "EN",
        "image": "https://m.media-amazon.com/images/M/MV5BZjdkOTU3MDktN2IxOS00OGEyLWFmMjktY2FiMmZkNWIyODZiXkEyXkFqcGdeQXVyMTMxODk2OTU@._V1_SX300.jpg"
    },
    {
        "title": "The Avengers",
        "year": "2012",
        "genre": "Action/Adventure/Sci-Fi",
        "rating": 8.0,
        "description": "Earth's mightiest heroes must come together and learn to fight as a team to stop Loki and his alien army from enslaving humanity.",
        "duration": "143 min",
        "language": "EN",
        "image": "https://m.media-amazon.com/images/M/MV5BNDYxNjQyMjAtNTdiOS00NGYwLWFmNTAtNThmYjU5ZGI2YTI1XkEyXkFqcGdeQXVyMTMxODk2OTU@._V1_SX300.jpg"
    },
    {
        "title": "Gladiator",
        "year": "2000",
        "genre": "Action/Adventure/Drama",
        "rating": 8.5,
        "description": "A former Roman General sets out to exact vengeance against the corrupt emperor who murdered his family and sent him into slavery.",
        "duration": "155 min",
        "language": "EN",
        "image": "https://m.media-amazon.com/images/M/MV5BMDliMmNhNDEtODUyOS00MjNlLTgxODEtN2U3NzIxMGVkZTA1L2ltYWdlXkEyXkFqcGdeQXVyNjU0OTQ0OTY@._V1_SX300.jpg"
    },
    {
        "title": "Titanic",
        "year": "1997",
        "genre": "Drama/Romance",
        "rating": 7.9,
        "description": "A seventeen-year-old aristocrat falls in love with a kind but poor artist aboard the luxurious, ill-fated R.M.S. Titanic.",
        "duration": "194 min",
        "language": "EN",
        "image": "https://m.media-amazon.com/images/M/MV5BMDdmZGU3NDQtY2E5My00ZTliLWIzOTUtMTY4ZGI1YjdiNjk3XkEyXkFqcGdeQXVyNTA4NzY1MzY@._V1_SX300.jpg"
    },
    {
        "title": "Avatar",
        "year": "2009",
        "genre": "Action/Adventure/Fantasy",
        "rating": 7.9,
        "description": "A paraplegic Marine dispatched to the moon Pandora on a unique mission becomes torn between following his orders and protecting the world he feels is his home.",
        "duration": "162 min",
        "language": "EN",
        "image": "https://m.media-amazon.com/images/M/MV5BZDA0OGQxNTItMDZkMC00N2UyLTg3MzMtYTJmNjg3Nzk5MzRiXkEyXkFqcGdeQXVyMjUzOTY1NTc@._V1_SX300.jpg"
    },
    {
        "title": "Jurassic Park",
        "year": "1993",
        "genre": "Adventure/Sci-Fi/Thriller",
        "rating": 8.2,
        "description": "A pragmatic paleontologist touring an almost complete theme park on an island in Central America is tasked with protecting a couple of kids after a power failure causes the park's cloned dinosaurs to run loose.",
        "duration": "127 min",
        "language": "EN",
        "image": "https://m.media-amazon.com/images/M/MV5BMjM2MDgxMDg0Nl5BMl5BanBnXkFtZTgwNTM2OTM5NDE@._V1_SX300.jpg"
    },
    {
        "title": "The Lion King",
        "year": "1994",
        "genre": "Animation/Adventure/Drama",
        "rating": 8.5,
        "description": "Lion prince Simba and his father are targeted by his bitter uncle, who wants to ascend the throne himself.",
        "duration": "88 min",
        "language": "EN",
        "image": "https://m.media-amazon.com/images/M/MV5BYTYxNGMyZTYtMjE3MS00MzNjLWFjNmYtMDk3N2FmM2JiM2M1XkEyXkFqcGdeQXVyNjY5NDU4NzI@._V1_SX300.jpg"
    },
    {
        "title": "Spider-Man: No Way Home",
        "year": "2021",
        "genre": "Action/Adventure/Fantasy",
        "rating": 8.2,
        "description": "With Spider-Man's identity now revealed, Peter asks Doctor Strange for help. When a spell goes wrong, dangerous foes from other worlds start to appear.",
        "duration": "148 min",
        "language": "EN",
        "image": "https://m.media-amazon.com/images/M/MV5BZWMyYzFjYTYtNTRjYi00OGExLWE2YzgtOGRmYjAxZTU3NzBiXkEyXkFqcGdeQXVyMzQ0MzA0NTM@._V1_SX300.jpg"
    },
    {
        "title": "The Social Network",
        "year": "2010",
        "genre": "Biography/Drama",
        "rating": 7.8,
        "description": "As Harvard student Mark Zuckerberg creates the social networking site that would become known as Facebook, he is sued by the twins who claimed he stole their idea.",
        "duration": "120 min",
        "language": "EN",
        "image": "https://m.media-amazon.com/images/M/MV5BOGUyZDUxZjEtMmIzMC00MzlmLTg4MGItZWJmMzBhZjE0Mjc1XkEyXkFqcGdeQXVyMTMxODk2OTU@._V1_SX300.jpg"
    },
    {
        "title": "Joker",
        "year": "2019",
        "genre": "Crime/Drama/Thriller",
        "rating": 8.4,
        "description": "In Gotham City, mentally troubled comedian Arthur Fleck is disregarded and mistreated by society. He then embarks on a downward spiral of revolution and bloody crime.",
        "duration": "122 min",
        "language": "EN",
        "image": "https://m.media-amazon.com/images/M/MV5BNGVjNWI4ZGUtNzE0MS00YTJmLWE0ZDctN2ZiYTk2YmI3NTYyXkEyXkFqcGdeQXVyMTkxNjUyNQ@@._V1_SX300.jpg"
    },
    {
        "title": "Oppenheimer",
        "year": "2023",
        "genre": "Biography/Drama/History",
        "rating": 8.3,
        "description": "The story of American scientist J. Robert Oppenheimer and his role in the development of the atomic bomb.",
        "duration": "180 min",
        "language": "EN",
        "image": "https://m.media-amazon.com/images/M/MV5BMDBmYTZjNjUtN2M1MS00MTQ2LTk2ODgtNzc2M2QyZGE5NTVjXkEyXkFqcGdeQXVyNzAwMjU2MTY@._V1_SX300.jpg"
    },
    {
        "title": "Toy Story",
        "year": "1995",
        "genre": "Animation/Adventure/Comedy",
        "rating": 8.3,
        "description": "A cowboy doll is profoundly threatened and jealous when a new spaceman action figure supplants him as top toy in a boy's bedroom.",
        "duration": "81 min",
        "language": "EN",
        "image": "https://m.media-amazon.com/images/M/MV5BMDU2ZWJlMjktMTRhMy00ZTA5LWEzNDgtYmNmZTEwZTViZWJkXkEyXkFqcGdeQXVyNDQ2OTk4MzI@._V1_SX300.jpg"
    },
    {
        "title": "The Batman",
        "year": "2022",
        "genre": "Action/Crime/Drama",
        "rating": 7.8,
        "description": "When a sadistic serial killer begins murdering key political figures in Gotham, Batman is forced to investigate the city's hidden corruption and question his family's involvement.",
        "duration": "176 min",
        "language": "EN",
        "image": "https://m.media-amazon.com/images/M/MV5BMDdmMTBiNTYtMDIzNi00NGVlLWIzMDYtZTk3MTQ3NGQxZGEwXkEyXkFqcGdeQXVyMzMwOTU5MDk@._V1_SX300.jpg"
    }
]

def populate_database():
    """Populate the DynamoDB movies table with data."""
    try:
        # Remove existing items first.
        scan_kwargs = {"ProjectionExpression": "title"}
        response = movies_table.scan(**scan_kwargs)
        existing_items = response.get("Items", [])

        while "LastEvaluatedKey" in response:
            scan_kwargs["ExclusiveStartKey"] = response["LastEvaluatedKey"]
            response = movies_table.scan(**scan_kwargs)
            existing_items.extend(response.get("Items", []))

        if existing_items:
            with movies_table.batch_writer() as batch:
                for item in existing_items:
                    batch.delete_item(Key={"title": item["title"]})

        print("Cleared existing movies from DynamoDB table")

        # Insert new movies in batch mode.
        with movies_table.batch_writer() as batch:
            for movie in movies_data:
                batch.put_item(Item=serialize_for_dynamodb(movie))

        print(f"Successfully inserted {len(movies_data)} movies into DynamoDB!")

        # Verify insertion.
        verify_kwargs = {"ProjectionExpression": "title, #yr, rating", "ExpressionAttributeNames": {"#yr": "year"}}
        verify_response = movies_table.scan(**verify_kwargs)
        inserted_items = verify_response.get("Items", [])
        while "LastEvaluatedKey" in verify_response:
            verify_kwargs["ExclusiveStartKey"] = verify_response["LastEvaluatedKey"]
            verify_response = movies_table.scan(**verify_kwargs)
            inserted_items.extend(verify_response.get("Items", []))

        count = len(inserted_items)
        print(f"Total movies in table: {count}")

        # Display sample.
        print("\nSample movies:")
        for movie in inserted_items[:3]:
            print(f"  - {movie['title']} ({movie.get('year', 'N/A')}) - Rating: {movie.get('rating', 'N/A')}")
        
        return True
    except Exception as e:
        print(f"Error populating database: {e}")
        return False

if __name__ == "__main__":
    print("Starting database population...")
    print("-" * 50)
    success = populate_database()
    print("-" * 50)
    if success:
        print("✓ Database populated successfully!")
    else:
        print("✗ Failed to populate database")
