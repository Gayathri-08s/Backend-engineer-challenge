from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from . import models, schemas, database, auth
import pika, json

router = APIRouter()

models.Base.metadata.create_all(bind=database.engine)

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

def publish_user_message(user_data: dict):
    """Send user-created event to RabbitMQ"""
    try:
        connection = pika.BlockingConnection(
            pika.ConnectionParameters(host="rabbitmq")  # container name from docker-compose
        )
        channel = connection.channel()
        channel.queue_declare(queue="user_queue")

        channel.basic_publish(
            exchange="",
            routing_key="user_queue",
            body=json.dumps(user_data)
        )
        connection.close()
        print("✅ Published user event:", user_data)
    except Exception as e:
        print(f"⚠️ Failed to publish user message: {e}")

@router.post("/", response_model=schemas.UserOut)
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    hashed_pw = auth.hash_password(user.password)
    db_user = models.User(username=user.username, hashed_password=hashed_pw)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)

    # ✅ publish to RabbitMQ
    publish_user_message({
        "id": db_user.id,
        "username": db_user.username
    })

    return db_user
