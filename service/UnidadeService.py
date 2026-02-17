from config.database import mysql

class UnidadeService:
    def find(request, conn):
        query =f"""
        select       *
        from        cadastro_unidade
        where       nome_fantasia = '{request['NO_FANTASIA']}'
    """
        result = mysql(query, conn)
        if result and len(result) > 0:
            return result[0][0]      
        return 0
