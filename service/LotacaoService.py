from config.database import mysql, execute_single_insert
from config.builds import build_insert_query
from service.InfraestuturaService import InfraestuturaService
class LotacaoService:
    def find(request,usuario_id, conn):
        query = f"""
            SELECT		    lt.id
            FROM			cadastro_lotacao lt
            JOIN			cadastro_infraestrutura ci
            ON				ci.id = lt.infraestrutura_id
            JOIN			cadastro_unidade cu
            ON				cu.id = ci.unidade_id
            WHERE			usuario_id = {usuario_id}
            -- AND			    nome_fantasia = '{request['NO_FANTASIA']}'
            LIMIT 1
        """
        result = mysql(query, conn)
        if result and len(result) > 0:
            return result[0][0]      
        return 0

    def insert(request, usuario_id, conn):
        params = {
            'infraestrutura_id': InfraestuturaService.insert(request,conn),
            'usuario_id': usuario_id,
            'ocupacao_id': 1368,
            'realiza_atendimento': 1,
            'ativo': 1,
            'created_lotacao_id': 1,
            'created_centro_custo_id': 4,
            'updated_lotacao_id':1,
            'updated_centro_custo_id': 4
        }
        fields = list(params.keys())
        
        if LotacaoService.find(request, usuario_id,conn):
            return LotacaoService.find(request, usuario_id,conn)
        else:
            return execute_single_insert(build_insert_query(params,fields,'cadastro_lotacao'), params,conn)