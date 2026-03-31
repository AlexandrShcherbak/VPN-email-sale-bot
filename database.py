from sqlalchemy import create_engine, Column, Integer, String, DateTime, Boolean, Float
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime
from config import config

engine = create_engine(config.DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True)
    telegram_id = Column(Integer, unique=True, nullable=False)
    username = Column(String, nullable=True)
    first_name = Column(String, nullable=True)
    last_name = Column(String, nullable=True)
    email = Column(String, nullable=True)
    phone = Column(String, nullable=True)
    
    # Статус
    status = Column(String, default="new")  # new, pdf_sent, email_collected, paid_start, paid_turnkey
    
    # Тариф
    tariff = Column(String, nullable=True)  # start, turnkey
    
    # Даты
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    paid_at = Column(DateTime, nullable=True)
    
    # Метрики
    emails_sent = Column(Integer, default=0)
    emails_opened = Column(Integer, default=0)
    
def init_db():
    Base.metadata.create_all(bind=engine)
    
def get_user(telegram_id: int):
    session = SessionLocal()
    user = session.query(User).filter(User.telegram_id == telegram_id).first()
    session.close()
    return user

def create_user(telegram_id: int, username: str = None, first_name: str = None, last_name: str = None):
    session = SessionLocal()
    user = User(
        telegram_id=telegram_id,
        username=username,
        first_name=first_name,
        last_name=last_name,
        status="new"
    )
    session.add(user)
    session.commit()
    session.close()
    return user

def update_user_email(telegram_id: int, email: str):
    session = SessionLocal()
    user = session.query(User).filter(User.telegram_id == telegram_id).first()
    if user:
        user.email = email
        user.status = "email_collected"
        user.updated_at = datetime.utcnow()
        session.commit()
    session.close()

def update_user_paid(telegram_id: int, tariff: str):
    session = SessionLocal()
    user = session.query(User).filter(User.telegram_id == telegram_id).first()
    if user:
        user.tariff = tariff
        user.status = f"paid_{tariff}"
        user.paid_at = datetime.utcnow()
        session.commit()
    session.close()