from fastapi import FastAPI
from .routes import router as user_router
import threading, pika

app = FastAPI(title="User Service")

# Root health check
@app.get("/")
def root():
    return {"message": "User Service is running"}

app.include_router(user_router, prefix="/users")


def consume_orders():
    """Optional: user-service consumes order events"""
    try:
        connection = pika.BlockingConnection(
            pika.ConnectionParameters(host="rabbitmq")
        )
        channel = connection.channel()
        channel.queue_declare(queue="order_queue")

        def callback(ch, method, properties, body):
            print("📩 User-Service received order:", body.decode())
            # 👉 here you could send an email, update profile, etc.

        channel.basic_consume(
            queue="order_queue",
            on_message_callback=callback,
            auto_ack=True
        )

        print(" [*] User-Service waiting for order messages...")
        channel.start_consuming()
    except Exception as e:
        print(f"⚠️ User-Service consumer failed: {e}")


@app.on_event("startup")
def on_startup():
    # start consumer in background thread
    thread = threading.Thread(target=consume_orders, daemon=True)
    thread.start()
