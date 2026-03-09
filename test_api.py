import requests
import config

# Test RapidAPI connection
url = "https://moviesdatabase.p.rapidapi.com/titles"

headers = {
    "X-RapidAPI-Key": config.RAPIDAPI_KEY,
    "X-RapidAPI-Host": "moviesdatabase.p.rapidapi.com"
}

querystring = {"list": "most_pop_movies", "limit": "6", "page": "1"}

print("Testing RapidAPI connection...")
print(f"URL: {url}")
print(f"Headers: {headers}")
print(f"Query: {querystring}")
print("-" * 50)

try:
    response = requests.get(url, headers=headers, params=querystring, timeout=10)
    print(f"Status Code: {response.status_code}")
    print("-" * 50)
    
    if response.status_code == 200:
        data = response.json()
        print(f"Response Type: {type(data)}")
        
        if isinstance(data, dict):
            print(f"Response Keys: {list(data.keys())}")
            
            # Check for results
            if 'results' in data:
                print(f"Number of results: {len(data['results'])}")
                if data['results']:
                    print(f"\nFirst movie sample:")
                    first_movie = data['results'][0]
                    print(f"Keys: {list(first_movie.keys())}")
                    print(f"Data: {first_movie}")
            elif 'entries' in data:
                print(f"Number of entries: {len(data['entries'])}")
        elif isinstance(data, list):
            print(f"List length: {len(data)}")
            if data:
                print(f"First item: {data[0]}")
        
        print("-" * 50)
        print("Full response:")
        print(response.text[:500])  # First 500 chars
        
    else:
        print(f"Error: {response.status_code}")
        print(f"Response: {response.text}")
        
except Exception as e:
    print(f"Exception occurred: {e}")
    import traceback
    traceback.print_exc()
