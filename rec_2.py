import pandas as pd

# Load the data
try:
    df = pd.read_csv('movies.csv')
    print("Successfully loaded movie database.\n")
except FileNotFoundError:
    print("Error: 'movies.csv' not found.")
    exit()

def get_recommendations():
    print("\n--- Movie Recommendation System ---")
    print("\nEnter a genre you like (e.g., Action, Animation, Sci-Fi, Drama, Comedy, Romance)")

    genre1 = input("Enter your first favorite genre: ").strip().lower()
    genre2 = input("Enter your second favorite genre: ").strip().lower()

    recommendations = df[
        df['genres'].str.contains(genre1, case=False, na=False) |
        df['genres'].str.contains(genre2, case=False, na=False)
    ]

    if not recommendations.empty:
        print(f"\nMovies matching '{genre1}' or '{genre2}':\n")

        for _, row in recommendations.iterrows():
            print(f"- {row['title']} ({row['genres']})")
    else:
        print("\nNo matching movies found.")

if __name__ == "__main__":
    while True:
        get_recommendations()

        cont = input("\nWould you like another recommendation? (y/n): ").lower()
        if cont != 'y':
            print("Goodbye!")
            break