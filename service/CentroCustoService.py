from config.database import mysql
import logging
from config.Logs import Logs

# from config.Logs import Logs
class CentroCustoService:
    def find(usuario_id, nome_fantasia,  usuario_id_v1, conn):
        query = f"""
            SELECT		    
                            ccc.id,
                            ccc.setor_id
            FROM			cadastro_centro_custo ccc
            JOIN			cadastro_infraestrutura ci
            ON				ccc.infraestrutura_id = ci.id
            JOIN			cadastro_unidade cu
            ON				cu.id = ci.unidade_id
            JOIN			cadastro_lotacao 
            ON				cadastro_lotacao.infraestrutura_id = ci.id
            WHERE			usuario_id = {usuario_id}
            -- AND			    nome_fantasia = '{nome_fantasia}'
            -- AND			    ccc.setor_id = 4
            limit           1
        """
        result = mysql(query, conn)
        if result and len(result) > 0:
            return result[0][0]
        else:
            Logs.log_to_csv_centro_custo('CentroCustoNaoEncontrado.csv',usuario_id_v1) 
        return None