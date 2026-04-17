__package__ = 'config'

import logging
from pathlib import Path
class log_manager: 
    def __init__(self):
        self.project_root = Path(__file__).resolve().parent.parent
        self.log_folder = self.project_root/'logs'
        self.logger_file = self.log_folder/'main.log'
  
    
    def get_logger(self):  
        logger = logging.getLogger(__name__)
        handler = logging.FileHandler(str(self.logger_file),'a')
        formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        logger.addHandler(handler)
        handler.setFormatter(formatter)
        return logger