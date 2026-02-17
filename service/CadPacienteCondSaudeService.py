from config.builds import build_insert_query, build_update_query
from config.database import execute_single_insert, mysql
from service.CadPacienteCondSaudeDoencaCardService import CadPacienteCondSaudeDoencaCardService
from service.CadPacienteCondSaudeDoencaRespService import CadPacienteCondSaudeDoencaRespService
from service.CadPacienteCondSaudeProblemasRinsService import CadPacienteCondSaudeProblemasRinsService


class CadPacienteCondSaudeService:
    def find(params,conn):
        query = f"""
            select      *
            from        cadastro_paciente_condicao_saude
            where       paciente_id = {params['paciente_id']}
        """
        result = mysql(query, conn)
        if result and len(result) > 0:
            return result[0][0] 
        
    def insert(request, problema_rins_id, doenca_respiratoria_id, doenca_cardiaca_id, conn):
        params = {
            'peso_id':  request['peso_id'],
            'paciente_id': request['paciente_id'],
            'internacao': request['internacao'],
            'internacao_motivo': request['internacao_motivo'],
            'doenca_cardiaca': doenca_cardiaca_id or 0,
            'problemas_rins': problema_rins_id or 0,
            'doenca_respiratoria': doenca_respiratoria_id or 0,
            'tratamento_saude_mental': request['tratamento_saude_mental'],
            'acamado': request['acamado'],
            'domiciliado': request['domiciliado'],
            'plantas_medicinais': request['plantas_medicinais'], 
            'plantas_medicinais_quais': request['plantas_medicinais_quais'],
            'praticas_integrativas': request['praticas_integrativas'],
            'outras_condicoes_primaria': request['outras_condicoes_primaria'],
            'outras_condicoes_secundaria': request['outras_condicoes_secundaria'],
            'outras_condicoes_terciaria': request['outras_condicoes_terciaria'],
            'created_at':request['created_at'],
            'updated_at':request['updated_at'],
            'created_lotacao_id': request['created_lotacao_id'],
            'created_centro_custo_id': request['created_centro_custo_id'],
            'updated_lotacao_id':request['updated_lotacao_id'],
            'updated_centro_custo_id': request['updated_centro_custo_id'],
        }
        fields = list(params.keys())

        existing  = CadPacienteCondSaudeService.find(params, conn)
        if existing:
            execute_single_insert(build_update_query(params, fields,'cadastro_paciente_condicao_saude','paciente_id'), params, conn)
            id = existing
        else:
            id = execute_single_insert(build_insert_query(params, fields, 'cadastro_paciente_condicao_saude'), params, conn)  

        CadPacienteCondSaudeDoencaCardService.insert(id, params, conn)
        CadPacienteCondSaudeDoencaRespService.insert(id,params,conn)
        CadPacienteCondSaudeProblemasRinsService.insert(id, params, conn)


