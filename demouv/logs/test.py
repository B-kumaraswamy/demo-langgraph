from logger import logging 

def addition(a, b):
    logging.debug(f"Adding {a} and {b}")
    return a + b

logging.debug("Addition function calling")
addition(3,5)