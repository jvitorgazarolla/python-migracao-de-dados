from config.builds import build_insert_query,build_update_query
from config.database import execute_single_insert, mysql
class PacienteResponsavel:
    def find(params, conn):
        sql = f"""
            select      *
            from        cadastro_paciente_responsavel
            where       paciente_id = {params['paciente_id']}
        """
        result = mysql(sql, conn)
        if result and len(result) > 0:
            return result[0][0]      
        return 0

    def insert(request, conn):
        params = {
            'paciente_id':request['paciente_id'],
            'responsavel_usuario_id' :request['usuario_id'],
            'responsavel_equipe_id': request['equipe_id'],
            'responsavel_data': request['data_usuario_responsavel'],
            'updated_at': request['updated_at'],
            'created_lotacao_id': request['created_lotacao_id'],
            'created_centro_custo_id':request['created_centro_custo_id'],
            'updated_lotacao_id':request['updated_lotacao_id'],
            'updated_centro_custo_id': request['updated_centro_custo_id']
        }
        
        fields = list(params.keys())
        existing = PacienteResponsavel.find(params, conn)
        if existing:
            execute_single_insert(build_update_query(params, fields, 'cadastro_paciente_responsavel', 'paciente_id'), params, conn)
        else:
            execute_single_insert(build_insert_query(params, fields,'cadastro_paciente_responsavel'),params,conn)