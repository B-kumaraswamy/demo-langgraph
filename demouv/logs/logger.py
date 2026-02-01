# Restart the kernel if it's not working properly. 
import logging 

# Configure logging
logging.basicConfig(
    filename='app.log',  # Log to a file named 'app.log'
    filemode='w',  # Overwrite the file each time
    level=logging.DEBUG,  # Set the logging level to DEBUG
    format='%(asctime)s -%(name)s - %(levelname)s - %(message)s',  # Log format
    datefmt='%Y-%m-%d %H:%M'  # Date format in log messages
)

