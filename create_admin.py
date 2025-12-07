from sqlalchemy.orm import Session
from database import SessionLocal, Base, engine
from models import Admin
from auth import hash_password

Base.metadata.create_all(bind=engine)

db: Session = SessionLocal()

admin_username = "amin"
admin_password = "hihello123"  # Change this!

# Check if admin exists
existing_admin = db.query(Admin).filter(Admin.username == admin_username).first()
if not existing_admin:
    new_admin = Admin(
        username=admin_username,
        hashed_password=hash_password(admin_password)
    )
    db.add(new_admin)
    db.commit()
    print("Admin created!")
else:
    print("Admin already exists.")

db.close()
