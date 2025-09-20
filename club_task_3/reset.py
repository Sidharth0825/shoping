import sys, os
from auth.database import Base, engine
from inventory import models  # <-- make sure this imports your Item model

sys.path.append(os.path.dirname(__file__))  # allows local imports

print("Dropping all tables...")
Base.metadata.drop_all(bind=engine)

print("Creating all tables...")
Base.metadata.create_all(bind=engine)

print("✅ Database reset complete")
