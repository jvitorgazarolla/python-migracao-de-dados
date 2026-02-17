from config.builds import build_insert_query 
from config.database import execute_many_inserts, mysql
class ObitoService:
    def find(params, conn):
        query = f"""
            select      *
            from        cadastro_obito
            where       cidadao_id = {params['cidadao_id']}
        """
        result = mysql(query, conn)
        if result and len(result) > 0:
            return result[0][0]      
        return 0
    def insert(cidadao_id, data_obito,conn):
        batch =[]
        params ={
            'cidadao_id':cidadao_id,
            'obito_em':data_obito
        }
        fields = list(params.keys())
        batch.append(params)

        if ObitoService.find(params,conn) is None:
            execute_many_inserts(build_insert_query(params,fields, 'cadastro_obito'), batch, conn)


