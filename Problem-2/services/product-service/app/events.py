from .rabbitmq import get_connection

def consume_orders():
    connection, channel = get_connection()
    channel.queue_declare(queue="order_queue")

    def callback(ch, method, properties, body):
        print("📩 Received order:", body.decode())
        # Here you could check product stock and update inventory

    channel.basic_consume(
        queue="order_queue",
        on_message_callback=callback,
        auto_ack=True
    )
    print("Waiting for order messages...")
    channel.start_consuming()
