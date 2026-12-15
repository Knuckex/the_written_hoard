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

The homepage contains forms that can be used to search the APIs.
The routes.py file acts as an orchestrator, calling the api functions and then passing the parsed results into the visualisation functions.
The visualisations ae passed back as figures, this is the recommended way of displaying matplotlib charts in flask applications. The end result is that the visualisations are displayed as images. 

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

Open a terminal in the root of the repo.

**Install Packages**
`python -m pip install -r requirements.txt`

**Run the application**
`python -m flask run`

Visit: TODO

---

## APIs 
---

### PoetryDb
https://github.com/thundercomb/poetrydb/blob/main/README.md

Accesses a database of poets and poetry. Selection is more limited than I hoped, seems to be maintained by an individual.
Our use case is to search poet information rather than individual poems. 

The call is made via a simple uri path, no api key required. I can't see anything mentioning usage limits, though this application is only making a several calls per minute at most.

### Itunes
https://performance-partners.apple.com/search-api#//apple_ref/doc/uid/TP40017632-CH5-SW1

This one also doesn't need an api key, though it is a query string rather than a simple path. 
We use it purely for a podcast search. Searching the episode title as this seems to return more relevant results. 

### OMDB
https://www.omdbapi.com/

Our use case is to do a search by film titles, and then to pull out specific information on the top 5 results.

### Open Library
https://openlibrary.org/developers/api?ref=public-apis

Open library gives better information than google books api for our purposes. I have registered my application and included the name in the user-agent header however, I would expect the usage rate is still limited to 1 request per second as I don't include my contact information in the request header.

Our use case is to search for an author. The author search returns potentially multiple results, we take the top result and assume it is correct.

### Combined APIs

---

