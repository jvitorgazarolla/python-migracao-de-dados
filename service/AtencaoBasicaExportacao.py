from config.builds import build_insert_query
from config.database import execute_sigle_insert_return_id
from config.database import mysql
from utils import getCliente

class AtencaoBasicaExportacaoService:
    def findLotacaoCentroCusto(conn):
        query = f"""
            select      created_lotacao_id,
                        created_centro_custo_id
            from        atencao_basica_exportacao
            ORDER BY 	created_at desc
            limit       1
        """
        result = mysql(query, conn)
        if result and len(result) > 0:
            return result
        return None
    
    def findUsuarioExportacaoId(conn):
        query = f"""
            select      usuario_id
            from        atencao_basica_exportacao
            join        cadastro_lotacao 
            on          atencao_basica_exportacao.created_lotacao_id = cadastro_lotacao.id   
            ORDER BY 	atencao_basica_exportacao.created_at desc
            limit       1
        """
        result = mysql(query, conn)
        if result and len(result) > 0:
            return result[0][0]
        return None

    def insert(uuid_ficha, data_atual, conn):
        if getCliente() == 'pirassununga':
            created_lotacao_id_exportacao = 1
            created_centro_custo_exportacao = 1
        else:
            lotacaoAndCentroCusto = AtencaoBasicaExportacaoService.findLotacaoCentroCusto(conn)
            created_lotacao_id_exportacao = lotacaoAndCentroCusto[0][0]
            created_centro_custo_exportacao = lotacaoAndCentroCusto[0][1]


        params = {
            'uuid': uuid_ficha,
            'created_at': data_atual,
            'updated_at': data_atual,
            'created_lotacao_id': created_lotacao_id_exportacao,
            'created_centro_custo_id': created_centro_custo_exportacao,
            'updated_lotacao_id': created_lotacao_id_exportacao,
            'updated_centro_custo_id':created_centro_custo_exportacao
        }

        fields = list(params.keys())
        return execute_sigle_insert_return_id(build_insert_query(params, fields, 'atencao_basica_exportacao'), params, conn)
