from config.database import mysql, execute_single_insert
from service.UnidadeService import UnidadeService
from config.builds import build_insert_query

class InfraestuturaService:
    def find(params,conn):
        query = f"""
            select      id
            from        cadastro_infraestrutura
            where       unidade_id = {params['unidade_id']}

        """
        result = mysql(query, conn)
        if result and len(result) > 0:
            return result[0][0]      
        return 0

    def insert(request, conn):
        params = {
            'unidade_id': UnidadeService.find(request, conn),
            'ativo': 1,
            'telefone': '00000000000'

        }
        fields = list(params.keys())

        if InfraestuturaService.find(params,conn):
            return InfraestuturaService.find(params,conn)
        else:
            return execute_single_insert(build_insert_query(params,fields,'cadastro_infraestrutura'), params,conn)