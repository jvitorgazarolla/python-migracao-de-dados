from config.builds import build_insert_query
from config.database import execute_single_insert

class CadCidadaoFatorRisco:
    def insert(cidadao_id,request, conn):
        fatores_risco = []
        if request['cancer'] == '1':
            fatores_risco.append(1)

        if request['diabetes'] == '1':
            fatores_risco.append(2)
        
        if request['hipertensao'] == '1':
            fatores_risco.append(4)

        if request['fumante'] == '1':
            fatores_risco.append(8)

        if request['gestante'] == '1':
            fatores_risco.append(11) 


        if request['usa_alcool'] == '1':
            fatores_risco.append(12) 

        if request['outras_drogas'] == '1':
            fatores_risco.append(13)

        if request['avc_derrame'] == '1':
            fatores_risco.append(14)

        if request['infarto'] == '1':
            fatores_risco.append(15)

        if request['hanseniase'] == '1':
            fatores_risco.append(16)

        if request['tuberculose'] == '1':
            fatores_risco.append(17)

        if request['fibromialgia'] == '1':
            fatores_risco.append(18)

        if request['transtorno_espectro_autista'] == '1':
            fatores_risco.append(19)

        itens = []

        if fatores_risco:
            for fator_risco in fatores_risco:
                itens.append({
                    'cidadao_id': cidadao_id,
                    'fator_risco_id': fator_risco,
                    'created_at':request['created_at'],
                    'updated_at':request['updated_at'],
                    'created_lotacao_id': request['created_lotacao_id'],
                    'created_centro_custo_id': request['created_centro_custo_id'],
                    'updated_lotacao_id':request['updated_lotacao_id'],
                    'updated_centro_custo_id': request['updated_centro_custo_id'],
                })
                fields = list(itens[0].keys())
            for params in itens:
                execute_single_insert(build_insert_query(params, fields, 'cadastro_cidadao_fator_risco'), params, conn) 


