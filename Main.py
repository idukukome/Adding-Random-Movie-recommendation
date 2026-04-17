import random
from textblob import TextBlob

# ---------------------------------------------------
# Sample Movie Dataset (Replace with CSV if needed)
# ---------------------------------------------------
movies = [
    {"title": "Inception", "genre": "Sci-Fi", "rating": 8.8,
     "overview": "A thief enters dreams to steal secrets."},

    {"title": "The Dark Knight", "genre": "Action", "rating": 9.0,
     "overview": "Batman faces the Joker in Gotham City."},

    {"title": "Interstellar", "genre": "Sci-Fi", "rating": 8.6,
     "overview": "A team travels through a wormhole to save humanity."},

    {"title": "La La Land", "genre": "Romance", "rating": 8.0,
     "overview": "A jazz musician and an actress fall in love."},

    {"title": "Inside Out", "genre": "Animation", "rating": 8.1,
     "overview": "A young girl’s emotions struggle to guide her."},
]

# ---------------------------------------------------
# Sentiment Analysis Function
# ---------------------------------------------------
def analyze_sentiment(text):
    polarity = TextBlob(text).sentiment.polarity
    if polarity > 0:
        return "positive", polarity
    elif polarity < 0:
        return "negative", polarity
    return "neutral", polarity

# ---------------------------------------------------
# Recommendation Functions
# ---------------------------------------------------
def recommend_by_genre(genre):
    return [m for m in movies if m["genre"].lower() == genre.lower()]

def recommend_by_mood(mood):
    mood_map = {
        "happy": ["Animation", "Romance"],
        "excited": ["Action", "Sci-Fi"],
        "thoughtful": ["Sci-Fi"],
        "love": ["Romance"]
    }
    genres = mood_map.get(mood.lower(), [])
    return [m for m in movies if m["genre"] in genres]

def recommend_by_rating(min_rating):
    return [m for m in movies if m["rating"] >= min_rating]

def random_recommendation():
    return random.choice(movies)

# ---------------------------------------------------
# Display Function
# ---------------------------------------------------
def show_movie(movie):
    sentiment, polarity = analyze_sentiment(movie["overview"])
    print("\n--- Movie Recommendation ---")
    print(f"Title: {movie['title']}")
    print(f"Genre: {movie['genre']}")
    print(f"IMDb Rating: {movie['rating']}")
    print(f"Overview Sentiment: {sentiment} (polarity={polarity:.2f})")
    print("-----------------------------\n")

# ---------------------------------------------------
# Main Chat Loop
# ---------------------------------------------------
def main():
    print("🎬 Movie Recommendation System")
    print("Options: genre, mood, rating, random, exit\n")

    while True:
        choice = input("Choose a recommendation type: ").lower()

        if choice == "genre":
            g = input("Enter genre: ")
            results = recommend_by_genre(g)
            if results:
                show_movie(random.choice(results))
            else:
                print("No movies found for that genre.\n")

        elif choice == "mood":
            m = input("Enter mood (happy, excited, thoughtful, love): ")
            results = recommend_by_mood(m)
            if results:
                show_movie(random.choice(results))
            else:
                print("No movies match that mood.\n")

        elif choice == "rating":
            r = float(input("Minimum IMDb rating: "))
            results = recommend_by_rating(r)
            if results:
                show_movie(random.choice(results))
            else:
                print("No movies above that rating.\n")

        elif choice == "random":
            show_movie(random_recommendation())

        elif choice == "exit":
            print("Goodbye!")
            break

        else:
            print("Invalid option.\n")


if __name__ == "__main__":
    main()
