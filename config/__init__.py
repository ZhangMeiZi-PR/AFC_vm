__package__ = 'config'
from .config_log import log_manager
def get_config_log():
    my_manager = log_manager()
    actual_logger = my_manager.get_logger()
    return actual_logger
    
print('config set!')

    
    


    