# AI Recommendation System

## Overview

This project is a simple movie recommendation system developed using Python and Pandas. The system recommends movies based on one or more genres entered by the user. It searches through a movie database stored in a CSV file and displays movies that match the user's preferred genres.

The project demonstrates the basic concepts of recommendation systems, data filtering, and user interaction through a command-line interface.

## Features

* Load movie data from a CSV file
* Recommend movies based on user-selected genres
* Support for multiple genre inputs
* Case-insensitive genre matching
* Interactive command-line interface
* Continuous recommendation loop until the user exits

## Technologies Used

* Python
* Pandas

## Dataset

The system uses a CSV file named `movies.csv`.

### Expected Columns

| Column Name | Description                      |
| ----------- | -------------------------------- |
|movie_id     | 1,2                              |  
| title       | Movie title                      |
| genres      | Genres associated with the movie |
 

### Example Dataset

```csv
movie_id,title,genres
1,The Matrix,Action|Sci-Fi
2,Inception,Action|Sci-Fi|Thriller
3,Toy Story,Animation|Comedy|Family
4,Titanic,Drama|Romance
```

## Project Structure

```text

├── movies.csv
├── recommendation_system.py
└── README.md
```

## Installation

### Clone the Repository

```bash
git clone <repository-url>
```

### Navigate to the Project Directory

```bash
cd movie-recommendation-system
```

### Install Required Library

```bash
pip install pandas
```

## Running the Application

Run the Python script:

```bash
python recommendation_system.py
```

## Usage

### Example Input

```text
Enter your first favorite genre: Action
Enter your second favorite genre: Sci-Fi
```

### Example Output

```text
Movies matching 'Action' or 'Sci-Fi':

- The Matrix (Action|Sci-Fi)
- Inception (Action|Sci-Fi|Thriller)
- Interstellar (Adventure|Drama|Sci-Fi)
```

## How It Works

1. Load movie data from the CSV file.
2. Accept genre preferences from the user.
3. Search the dataset for matching genres.
4. Display recommended movies.
5. Allow the user to request additional recommendations.

## Recommendation Logic

The recommendation system uses content-based filtering through genre matching.

### Process

* Convert user input to lowercase.
* Search the `genres` column for matching keywords.
* Return movies containing one or more selected genres.
* Display matching movie titles and genres.

## Learning Outcomes

This project demonstrates:

* Data handling using Pandas
* CSV file processing
* User input validation
* Data filtering techniques
* Basic recommendation system concepts
* Content-based recommendation approaches


## Conclusion

This project provides a simple implementation of a movie recommendation system using genre-based filtering. It serves as a beginner-friendly introduction to recommendation systems and demonstrates how user preferences can be used to generate personalized movie suggestions.
