import logging 

logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M',
    handlers=[
        logging.FileHandler('app.log'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger('Arithmetic operations')

def add(a, b):
    result = a + b
    logger.debug(f"Adding {a} and {b}")
    return a + b

def subtract(a, b):
    result = a - b
    logger.debug(f"Subtracting {a} and {b}")
    return a - b

def multiply(a, b):
    result = a * b
    logger.debug(f"Multiplying {a} and {b}")
    return a * b        

def divide(a, b):
    try:
        result = a / b
        logger.debug(f"Dividing {a} and {b}")
        return a / b
    except ZeroDivisionError as e:
        logger.error(f"Error: {e}")
        return None
    
add(10, 5)
subtract(10, 5)
multiply(10, 5)
divide(10, 5)
divide(10, 0)