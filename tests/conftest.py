import pytest
from server import app
from config.database import db

@pytest.fixture
def client():
    app.config["TESTING"] = True
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///:memory:"
    app.config["JWT_SECRET_KEY"] = "test-secret-key"

    with app.app_context():
        db.create_all()
        with app.test_client() as testing_client:
            yield testing_client
        db.session.remove()
        db.drop_all()
