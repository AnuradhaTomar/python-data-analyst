from logger import logging

def add(a,b):
    logging.debug("The addition is taking place.")
    return a+b
logging.debug("The addition function is called successfully")
add(2,3)