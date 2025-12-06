import logging

_logger = None

def setup_logger(name="psi_character_bot"):
    global _logger
    if _logger:
        return _logger
    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)
    ch = logging.StreamHandler()
    fmt = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    ch.setFormatter(logging.Formatter(fmt))
    logger.addHandler(ch)
    _logger = logger
    return logger

def get_logger():
    return setup_logger()
