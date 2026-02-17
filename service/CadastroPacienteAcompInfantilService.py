from config.database import execute_single_insert
from config.builds import build_insert_query

class CadastroPacienteAcompInfantilService:
    def insert(cadastro_individual_id,params,request, conn):
        acompanhamentosInfantis = []
        if request['CRIANCAS_ADULTO'] == 1:
            acompanhamentosInfantis.append(1) 

        if request['CRIANCAS_OUTRAS_CRIANCAS'] == 1:
            acompanhamentosInfantis.append(2)

        if request['CRIANCAS_ADOLESCENTE'] == 1:
            acompanhamentosInfantis.append(3)

        if request['CRIANCAS_SOZINHA'] == 1:
            acompanhamentosInfantis.append(4)

        if request['CRIANCAS_CRECHE'] == 1:
            acompanhamentosInfantis.append(5)

        if request['CRIANCAS_OUTRO'] == 1:
            acompanhamentosInfantis.append(6)


        itensAtbCadIndAcompanhamentoInfantil = []  
        itensCadPacienteInfoSocialAcompanhamentoInfatil = [] 
              

        if acompanhamentosInfantis:
            for acompanhamentoInfantil in acompanhamentosInfantis:  
                itensAtbCadIndAcompanhamentoInfantil.append({
                    'cadastro_individual_id': cadastro_individual_id,
                    'acompanhamento_infantil_id': acompanhamentoInfantil,
                    'created_at': params['created_at'],
                    'created_lotacao_id': params['created_lotacao_id'],
                    'created_centro_custo_id': params['created_centro_custo_id']
                }) 
                FieldsAtbCadIndAcompanhamentoInfantil = list(itensAtbCadIndAcompanhamentoInfantil[0].keys())

                itensCadPacienteInfoSocialAcompanhamentoInfatil.append({
                    'paciente_informacao_social_id': params['paciente_informacao_social_id'],
                    'acompanhamento_infantil_id': acompanhamentoInfantil,
                    'created_at': params['created_at'],
                    'created_lotacao_id': params['created_lotacao_id'],
                    'created_centro_custo_id': params['created_centro_custo_id']  
                })
                fieldsCadPacienteInfoSocialAcompanhamentoInfatil = list(itensCadPacienteInfoSocialAcompanhamentoInfatil[0].keys())


                for params in itensAtbCadIndAcompanhamentoInfantil:
                    execute_single_insert(build_insert_query(params, FieldsAtbCadIndAcompanhamentoInfantil, 'atencao_basica_cadastro_individual_acompanhamento_infantil'), params, conn)
               

                for params in itensCadPacienteInfoSocialAcompanhamentoInfatil:
                    execute_single_insert(build_insert_query(params, fieldsCadPacienteInfoSocialAcompanhamentoInfatil, 'cadastro_paciente_informacao_social_acompanhamento_infantil'), params, conn)
               



