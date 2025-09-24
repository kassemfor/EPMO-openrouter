import os
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./pmo.db")
HOST = os.getenv("HOST", "127.0.0.1")
PORT = int(os.getenv("PORT", "8050"))
DEBUG = os.getenv("DEBUG", "true").lower() == "true"
