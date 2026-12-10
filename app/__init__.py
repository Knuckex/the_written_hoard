from flask import Flask
from flask_bootstrap import Bootstrap4
from .routes import root_bp
from .services.apis.ApiClient import ApiClient

def create_app():
    app = Flask(__name__)

    bootstrap = Bootstrap4(app)

    app.register_blueprint(root_bp)
    app.config.from_object("config.Config")

    #open library asks that we include a user-agent for id
    app.extensions["open_library_api"] = ApiClient(
        app.config["OPEN_LIBRARY_BASE_URL"],
        headers={"User-Agent": "bfmlvl6cw1"}
    )

    app.extensions["poetrydb_api"] = ApiClient(
        app.config["POETRYDB_BASE_URL"]
    )

    app.extensions["omdb_api"] = ApiClient(
        app.config["OMDB_BASE_URL"]
    )

    app.extensions["itunes_api"] = ApiClient(
        app.config["ITUNES_BASE_URL"]
    )

    return app