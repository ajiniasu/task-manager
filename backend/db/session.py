from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from core.config import getSettings


settings = getSettings()
engine = create_engine(settings.DATABASE_URL)
Sessionlocal = sessionmaker(bind = engine)


def get_db():
    db = Sessionlocal()
    try:
        yield db
    finally:
        db.close()