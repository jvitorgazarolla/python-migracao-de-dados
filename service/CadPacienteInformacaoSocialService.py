
from config.builds import build_insert_query, build_update_query
from config.database import execute_single_insert, mysql
class CadPacienteInformacaoSocialService:
    def find(params, conn):
        sql = f"""
            select      id
            from        cadastro_paciente_informacao_social
            where       paciente_id = {params['paciente_id']}
        """

        result = mysql(sql, conn)
        if result and len(result) > 0:
            return result[0][0]      
        return 0
    def insert(request, conn):
        params = {
            'paciente_id': request['paciente_id'],
            'responsavel': request['responsavel'],
            'responsavel_cidadao_id': request['responsavel_cidadao_id'],
            'parentesco_responsavel_id':request['parentesco_responsavel_id'],
            'curso_id': request['curso_id'],
            'orientacao_sexual': request['orientacao_sexual'],
            'orientacao_sexual_id': request['orientacao_sexual_id'],
            'deficiente': request['deficiente'],
            'frequenta_escola_creche': request['frequenta_escola_creche'],
            'situacao_mercado_trabalho_id': request['situacao_mercado_trabalho_id'],
            'frequenta_cuidador_tradicional': request['frequenta_cuidador_tradicional'],
            'participa_grupo_comunitario': request['participa_grupo_comunitario'],
            'plano_saude': request['plano_saude'],
            'motivo_saida_data': request['motivo_saida_data'],
            'recusa_cadastro': request['recusa_cadastro'],
            'created_at':request['created_at'],
            'updated_at':request['updated_at'],
            'created_lotacao_id': request['created_lotacao_id'],
            'created_centro_custo_id': request['created_centro_custo_id'],
            'updated_lotacao_id':request['updated_lotacao_id'],
            'updated_centro_custo_id': request['updated_centro_custo_id'],
            
        }
        fields = list(params.keys())
        existing = CadPacienteInformacaoSocialService.find(params, conn)
        if existing:
            return execute_single_insert(build_update_query(params, fields, 'cadastro_paciente_informacao_social', 'paciente_id'), params, conn)
        else:
            return execute_single_insert(build_insert_query(params, fields, 'cadastro_paciente_informacao_social'), params, conn) 