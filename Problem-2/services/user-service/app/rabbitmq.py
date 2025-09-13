import pika

def get_connection():
    # "rabbitmq" is the service name from docker-compose.yml
    connection = pika.BlockingConnection(
        pika.ConnectionParameters(host="rabbitmq")
    )
    channel = connection.channel()
    return connection, channel
