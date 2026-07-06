from flask import Flask
from flask_smorest import Api
from flask_cors import CORS
from resources.purchase import blp as PurchaseBlueprint

def create_app():
    app = Flask(__name__)

    app.config["API_TITLE"] = "Purchase Information Service"
    app.config["API_VERSION"] = "v1"
    app.config["OPENAPI_VERSION"] = "3.0.3"
    app.config["OPENAPI_URL_PREFIX"] = "/"
    app.config["OPENAPI_JSON_PATH"] = "openapi.json"
    app.config["PROPAGATE_EXCEPTIONS"] = True

    CORS(app, origins=[
        "https://dash-p-o-lookup-f8zlgm.flutterflow.app",
        "https://app.flutterflow.io"
    ])

    api = Api(app)
    api.register_blueprint(PurchaseBlueprint)

    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)