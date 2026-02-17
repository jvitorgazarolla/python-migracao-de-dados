from config.builds import build_insert_query 
from config.database import execute_many_inserts 
class DoencasAndProblemasService:
    def doencaCardiaca(cadastro_individual_id,doenca_cardiaca_id, conn):
        cadastro_individual_id = cadastro_individual_id[0] if isinstance(cadastro_individual_id, list) else cadastro_individual_id
        batch = []
        params ={
            'cadastro_individual_id':cadastro_individual_id,
            'doenca_cardiaca_id':doenca_cardiaca_id

        }
        fields = list(params.keys())
        batch.append(params)
        execute_many_inserts(build_insert_query(params,fields, 'atencao_basica_cadastro_individual_doenca_cardiaca'), batch, conn)


    def ProblemaRins(cadastro_individual_id,problema_rins_id, conn):
        cadastro_individual_id = cadastro_individual_id[0] if isinstance(cadastro_individual_id, list) else cadastro_individual_id
        batch = []
        params ={
            'cadastro_individual_id':cadastro_individual_id,
            'problemas_rins_id':problema_rins_id

        }
        fields = list(params.keys())
        batch.append(params)
        execute_many_inserts(build_insert_query(params,fields, 'atencao_basica_cadastro_individual_problemas_rins'), batch, conn)
    
    def doencaRespiratoria(cadastro_individual_id,doenca_respiratoria_id, conn):
        cadastro_individual_id = cadastro_individual_id[0] if isinstance(cadastro_individual_id, list) else cadastro_individual_id
        batch = []
        params ={
            'cadastro_individual_id':cadastro_individual_id,
            'doenca_respiratoria_id':doenca_respiratoria_id

        }
        fields = list(params.keys())
        batch.append(params)
        execute_many_inserts(build_insert_query(params,fields, 'atencao_basica_cadastro_individual_doenca_respiratoria'), batch, conn)


    def deficienciaBase(cadastro_individual_id,deficiencia_base_id, conn):
        cadastro_individual_id = cadastro_individual_id[0] if isinstance(cadastro_individual_id, list) else cadastro_individual_id
        batch = []
        params ={
            'cadastro_individual_id':cadastro_individual_id,
            'deficiencia_base_id':deficiencia_base_id
        }
        fields = list(params.keys())
        batch.append(params)
        execute_many_inserts(build_insert_query(params,fields, 'atencao_basica_cadastro_individual_deficiencia_base'), batch, conn)