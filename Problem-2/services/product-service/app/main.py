from fastapi import FastAPI
from app.routes import router as product_router
from app.database import Base, engine
import threading, pika

app = FastAPI(title="Product Service")


@app.get("/")
def root():
    """Health check endpoint"""
    return {"message": "✅ Product Service is running"}


@app.on_event("startup")
def on_startup():
    # Create tables on startup
    Base.metadata.create_all(bind=engine)

    # 🔄 Start RabbitMQ consumer in background
    def consume_orders():
        try:
            connection = pika.BlockingConnection(
                pika.ConnectionParameters(host="rabbitmq")
            )
            channel = connection.channel()
            channel.queue_declare(queue="order_queue")

            def callback(ch, method, properties, body):
                print("📦 Product-Service received order:", body.decode())
                # TODO: Update product stock here

            channel.basic_consume(
                queue="order_queue",
                on_message_callback=callback,
                auto_ack=True
            )
            print(" [*] Product-Service waiting for order messages. To exit press CTRL+C")
            channel.start_consuming()
        except Exception as e:
            print(f"⚠️ Product-Service consumer failed: {e}")

    thread = threading.Thread(target=consume_orders, daemon=True)
    thread.start()


# Register routes
app.include_router(product_router, prefix="/products", tags=["Products"])
