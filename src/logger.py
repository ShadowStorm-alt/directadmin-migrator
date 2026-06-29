import logging

logging.basicConfig(
    filename='logs/migration.log',
    level=logging.INFO
)

def log(msg):
    logging.info(msg)
