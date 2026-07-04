from config.db import session_local

def db_con():
    db = session_local()
    try:
        print("db connected successfully")
        yield db
    finally:
        db.close()


