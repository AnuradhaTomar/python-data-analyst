import logging

# logging setting
logging.basicConfig(
    level=logging.DEBUG,
    format = '%(asctime)s-%(name)s-%(levelname)s-%(message)s',
    datefmt= '%Y-%m-%d %H:%M:%S',
    handlers=[
        logging.FileHandler('App1.log'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger("ArithmeticWorld")

# add
def add(a,b):
    result = a+b
    logger.debug(f"Adding {a} and {b} = {result}")
    return result
# Sub
def sub(a,b):
    result = a-b
    logger.debug(f"Subtract {a} - {b} = {result}")
    return result

def multi(a,b):
    result = a*b
    logger.debug(f"multiply {a} and {b} = {result}")
    return result

def divide(a,b):
    try:
        result = a/b
        logger.debug(f"divide {a} by {b} = {result}")
        return result
    except ZeroDivisionError as err:
        logger.error(err)

add(2,2)
sub(5,3)
multi(5,3)
divide(8,0)