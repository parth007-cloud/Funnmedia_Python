from logger import logging 
def add(a,b):
    logging.debug("The addition operation is taking place")
    return a+b

logging.debug("The add function is being called") 
add(5, 10)