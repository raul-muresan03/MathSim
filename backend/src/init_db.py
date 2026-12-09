import src.models  # noqa: F401
from src.database import Base, engine

if __name__ == "__main__":
    Base.metadata.create_all(bind=engine)
