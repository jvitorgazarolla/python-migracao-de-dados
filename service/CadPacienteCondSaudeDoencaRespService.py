from config.builds import build_insert_query
from config.database import execute_single_insert

class CadPacienteCondSaudeDoencaRespService :
    def find(request, conn):
        return 0
    
    def insert(id ,request, conn):
        params = {
            'paciente_condicao_saude_id': id,
            'doenca_respiratoria_id': request['doenca_respiratoria'],
            'created_at':request['created_at'],
            'updated_at':request['updated_at'],
            'created_lotacao_id': request['created_lotacao_id'],
            'created_centro_custo_id': request['created_centro_custo_id'],
            'updated_lotacao_id':request['updated_lotacao_id'],
            'updated_centro_custo_id': request['updated_centro_custo_id'],

        }
        fields = list(params.keys())
        if(params['doenca_respiratoria_id']):
            execute_single_insert(build_insert_query(params, fields, 'cadastro_paciente_condicao_saude_doenca_respiratoria'), params, conn) 
