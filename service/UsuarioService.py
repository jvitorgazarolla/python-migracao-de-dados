from config.database import mysql
import logging
logging.basicConfig(filename='CentroCusto.txt', level=logging.INFO, format='%(message)s')
_usuario_cache = {}
def getUsuarioId(cd_usuario_sistema, conn):
    cache_key = (cd_usuario_sistema)

    if cache_key in _usuario_cache:
        return _usuario_cache[cache_key]
    
    query = f"""
        select      id
        from        cadastro_usuario
        where       cd_usuario_sistema_v1 = '{cd_usuario_sistema}'
    """
    result = mysql(query, conn)

    usuario_id = result[0][0] if result else None
    _usuario_cache[cd_usuario_sistema] = usuario_id
    
    if usuario_id is None:
        logging.info(f"{cd_usuario_sistema},")
     

    return usuario_id


def getUsuarioOcupacaoId(codigo, conn):   
    query = f"""
        select      id
        from        ocupacao
        where       codigo = {codigo}
    """
    result = mysql(query, conn)
    
    if result and len(result) > 0:
        return result[0][0] 
    return None 

