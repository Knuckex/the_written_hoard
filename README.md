# The Written Hoard
---

The Written Hoard is proof of concept website designed to assist users within the publishing industries to conduct research into existing media, identifying opportunities by seeing gaps in bodies of work, e.g. a film director that has never done an interview, or a film franchise that has not had a new release within the past x years. Originally envisaged as relating to written media, it has now been expanded to include audio and visual mediums due to the limitations of free APIs.

---

## Features

- Stylish design
- Concise structure
- Access to 4 databases via API calls
- Custom searches via forms
- Basic data visualisation

---

## Tech Stack 

- Language: Python
- Framework: Flask
- Frontend: HTML + CSS
- Backend: Python

### 3rd Party APIs Used

- PoetryDb
- OMDB
- Itunes
- Open Library

---

## Repository Structure
```
the_written_hoard/
|-- app
|   |-- forms
|   |   |-- CombinedApiForm.py
|   |   |-- ItunesForm.py
|   |   |-- OmdbForm.py
|   |   |-- OpenLibraryForm.py
|   |   \-- PoetryDbForm.py
|   |-- services
|   |   |-- apis
|   |   |   |-- ApiClient.py
|   |   |   |-- combined_api.py
|   |   |   |-- itunes.py
|   |   |   |-- omdb.py
|   |   |   |-- open_library.py
|   |   |   \-- poetrydb.py
|   |   \-- visualisation
|   |       |-- combined_api.py
|   |       |-- omdb.py
|   |       |-- open_library.py
|   |       \-- poetrydb.py
|   |-- static
|   |   \-- site.css
|   |-- templates
|   |   |-- combined_api.html
|   |   |-- home.html
|   |   |-- itunes_api.html
|   |   |-- master.html
|   |   |-- omdb_api.html
|   |   |-- open_library_api.html
|   |   \-- poetrydb_api.html
|   |-- __init__.py
|   \-- routes.py
|-- .env
|-- .gitignore
|-- config.py
|-- README.md
\-- run.py
```
---

## Architecture Overview
### Frontend

- HTML using flask templates
- Styling with Bootstrap via flask-bootstrap
- Forms using Flask-WTF 

### Backend

- Routing done via flask routes.py file
- API calls done using requests library. Generic ApiClient class for re-usability
- Data parsing with pandas
- Visualisation with matplotlib 
- Forms defined in classes   

### Primary Flow

The various pages in the api section contains forms that are used to hit the APIs.
The routes.py file acts as an orchestrator, calling the api functions and then passing the parsed results into the visualisation functions. The api calls are inside `[app/services/apis/]`.
The visualisations are constructed inside `[app/services/visualisation/]` are passed back as figures, this is the recommended way of displaying matplotlib charts in flask applications. The end result is that the visualisations are displayed as images. 
Data parsing is done in both the api and visualisation files, mainly using pandas.

---

## Quickstart

### Context
I will write this quickstart in a way that is relevant to this particular scenario, i.e. a coursework application where the files are provided via a submission. 
I have used github as source control, the repo is here: https://github.com/Knuckex/the_written_hoard
The only difference between the repo and my submission should be that my submitted work includes a .env file. The .env file contains configuration information and API keys, it is normally excluded from source control for this reason.


### Prerequisites

- Python 3.14
- .env file **included with submission**
- pip, normally included with python installations

### Setup/Installations

Open the project in the IDE/code editor of your choice.

Open a cmd terminal in the root of the repo.

**Install Packages**
The .venv folder is included here in the submission as well but you can also install the necessary packages manually:
`python -m pip install -r requirements.txt`

**Run the application**
Instructions for a command prompt terminal:  
`python -m flask run`

For me the site runs on http://127.0.0.1:5000/ but it should say in your terminal

---

## 3rd Party APIs 
| API | Used for | Key needed |
|-----|----------|------------|
| [iTunes Search](#itunes-search-api) | Podcast episode search | No |
| [OMDb](#omdb-api) | Film and TV search | Yes |
| [Open Library](#open-library-api) | Author search | No |
| [PoetryDB](#poetrydb-api) | Poet search | No |

All calls go through a shared `ApiClient` class (`[app/services/api_client.py]`), which sends GET requests and expects JSON. Requests time out after 3 seconds and are retried up to 3 times, with increasing delays, on connection errors or status codes 429, 500, 502, 503 and 504. If a request still fails, a message is displayed on the frontend. In case of a more fundamental error, try/catch blocks should mean that the error is printed to the console. 

Base URLs and paths are set in `.env`:

### PoetryDb
Looks up poet biographies for the `[app/templates/poetrydb_api.html] + `[app/templates/combined_api.html]` pages`. [Official docs](https://github.com/thundercomb/poetrydb#readme)

- **Authentication:** none
- **Used in:** `search_poets()` in `[app/services/apis/poetrydb.py]`
- **Rate limit:** none documented
- **Attribution:** data from [PoetryDB](https://poetrydb.org), licensed under CC BY 4.0

| Method | Endpoint | Parameters | Purpose |
|--------|----------|------------|---------|
| GET | `/author/{name}/info` | `name` | Get biographies of matching poets |

### Itunes
Searches podcast episodes for the `[app/templates/itunes_api.html]` + `[app/templates/combined_api.html]` pages. [Official docs](https://performance-partners.apple.com/search-api)

- **Authentication:** none
- **Used in:** `search_podcasts()` in `[app/services/apis/itunes.py]`
- **Rate limit:** approximately 20 calls per minute

| Method | Endpoint | Parameters | Purpose |
|--------|----------|------------|---------|
| GET | `/search` | `term`, `media=podcast`, `entity=podcastEpisode` | Search podcast episodes |


### OMDB
Searches films and TV shows for the `[app/templates/omdb_api.html]` page. [Official docs](https://www.omdbapi.com)

- **Authentication:** API key, set as `OMDB_API_KEY` in `.env`
- **Used in:** `search_films()` in `[app/services/apis/omdb.py]`
- **Rate limit:** 1,000 requests per day on the free tier
- **Attribution:** data from OMDb, licensed under CC BY-NC 4.0 (non-commercial use only)

| Method | Endpoint | Parameters | Purpose |
|--------|----------|------------|---------|
| GET | `/` | `s`, `apikey` | Search films and TV shows by title |

### Open Library
Searches authors for the `[app/templates/open_library_api.html]` + `[app/templates/combined_api.html]` pages. [Official docs](https://openlibrary.org/developers/api)

- **Authentication:** none
- **Used in:** `search_authors()` in `[app/services/apis/open_library.py]`
- **Rate limit:** 1 request per second, or 3 per second with an identifying `User-Agent` header

| Method | Endpoint | Parameters | Purpose |
|--------|----------|------------|---------|
| GET | `/search/authors.json` | `q` | Search authors by name |

### Combined APIs

Searches authors, poets, and podcast episodes using the above apis. 
Used in `[app/services/apis/combined_api.py]` for `[app/templates/combined_api.html]`

---

