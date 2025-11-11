# utils/error_handler.py
import logging
import traceback
from functools import wraps
from typing import Callable, Any

class ScrapingError(Exception):
    """Exceção personalizada para erros de scraping"""
    pass

class ParsingError(Exception):
    """Exceção personalizada para erros de parsing"""
    pass

def retry_on_failure(max_retries: int = 3, delay: float = 2.0):
    """Decorator para retry automático em caso de falha"""
    def decorator(func: Callable) -> Callable:
        @wraps(func)
        def wrapper(*args, **kwargs) -> Any:
            logger = logging.getLogger(func.__module__)
            
            for attempt in range(max_retries):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    if attempt == max_retries - 1:
                        logger.error(f"Falha após {max_retries} tentativas em {func.__name__}: {e}")
                        raise
                    
                    logger.warning(f"Tentativa {attempt + 1} falhou em {func.__name__}: {e}")
                    time.sleep(delay * (attempt + 1))  # Backoff exponencial
            
            return None
        return wrapper
    return decorator

def log_execution_time(func: Callable) -> Callable:
    """Decorator para logar tempo de execução"""
    @wraps(func)
    def wrapper(*args, **kwargs) -> Any:
        logger = logging.getLogger(func.__module__)
        start_time = time.time()
        
        try:
            result = func(*args, **kwargs)
            execution_time = time.time() - start_time
            logger.info(f"{func.__name__} executado em {execution_time:.2f}s")
            return result
        except Exception as e:
            execution_time = time.time() - start_time
            logger.error(f"{func.__name__} falhou após {execution_time:.2f}s: {e}")
            raise
    
    return wrapper