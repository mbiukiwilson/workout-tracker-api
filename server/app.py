from flask import Flask

from config import Config
from extensions import db, migrate, ma

app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)
migrate.init_app(app, db)
ma.init_app(app)

# Import models
import models

# Import routes
from routes import *

if __name__ == "__main__":
    app.run(debug=True)