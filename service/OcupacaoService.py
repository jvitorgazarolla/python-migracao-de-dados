from config.database import mysql
from utils import FieldsTreatments
_ocupacao_cache = {}
def getOcupacaoId(codigo, conn):
    cache_key = str(codigo).strip() if codigo is not None else None

    if cache_key in _ocupacao_cache:
        return _ocupacao_cache[cache_key]
    
    query = f"""
        select      id
        from        ocupacao
        where       codigo {FieldsTreatments(codigo)}
    """
    result = mysql(query, conn)

    ocupacao_id = result[0][0] if result else None
    _ocupacao_cache[codigo] = ocupacao_id

    return ocupacao_id 
   
