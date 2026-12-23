from app.core.db.database import SessionLocal
from app.core.models.user import User
from app.core.security import hash_password


db = SessionLocal()

admin = User(
    email="admin@bahubali.com",
    phone=9999999999,
    hashed_password=hash_password("Bahubali123"),
    is_admin=True,
    is_active=True,
)

db.add(admin)
db.commit()
db.close()

print("admin created")