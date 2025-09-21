from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# 1. Define the database URL. This will create a file named `database.db`
# in the root directory of your project.
DATABASE_URL = "sqlite:///./database.db"

# 2. Create the SQLAlchemy engine. The `connect_args` is only needed for SQLite.
engine = create_engine(
    DATABASE_URL, connect_args={"check_same_thread": False}
)

# 3. Create a SessionLocal class. Each instance of this class will be a
# database session.
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# 4. Create a Base class. Our ORM models will inherit from this class.
Base = declarative_base()