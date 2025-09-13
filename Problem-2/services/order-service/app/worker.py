from celery import Celery

celery = Celery(
    "worker",
    broker="amqp://guest:guest@rabbitmq:5672//",
    backend="redis://redis:6379/0"
)

@celery.task
def process_payment(order_id: int):
    # dummy logic
    return {"order_id": order_id, "status": "PAID"}
