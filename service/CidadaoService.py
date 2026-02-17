from config.database import mysql, mysqlUpdate


def getPacienteId(cidadao_id, conn):
    query = f"""
        select      id 
        from        cadastro_paciente
        where       cidadao_id = '{cidadao_id}'
    """
    result = mysql(query, conn)
    if result and len(result) > 0:
        return result[0][0]  # Retorna o primeiro valor da tupla
    return None  # Retorna None se não houver registros

def getCidadaoId(cidadao_id, conn):
    query = f"""
        select      id 
        from        cadastro_cidadao
        where       cidadao_id = '{cidadao_id}'
    """
    result = mysql(query, conn)
    if result and len(result) > 0:
        return result[0][0]  # Retorna o primeiro valor da tupla
    return None  # Retorna None se não houver registros

def getComunidadeTradicionalId(descricao, conn):
    query = f"""
        select      id
        from        atencao_basica_cadastro_comunidade_tradicional
        where       descricao = '{descricao}'
    """

    result = mysql(query, conn)
    if result and len(result) > 0:
        return result[0][0]  # Retorna o primeiro valor da tupla
    return None  # Retorna None se não houver registros

def getDomicilioId(cidadao_id, conn):
    query = f"""
        select      domicilio_id
        from        cadastro_cidadao 
        where       id = {cidadao_id}
    """
    result = mysql(query, conn)
    if result and len(result) > 0:
        return result[0][0]  # Retorna o primeiro valor da tupla
    return None  # Retorna None se não houver registros

def updateDomicilio(cidadao_id, domicilio_id, conn):
    query = f"""
        update      cadastro_cidadao
        set         domicilio_id = {domicilio_id}  
        where       id = {cidadao_id}
    """
    execute = mysqlUpdate(query, conn)

    
    
     
    