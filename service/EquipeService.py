from config.database import mysql
import logging
from config.Logs import Logs
from utils import FieldsTreatments, getCliente
# logging.basicConfig(filename='EquipeNaoEncontrada.txt', level=logging.INFO, format='%(message)s')
_equipe_cache = {}
def getEquipeId(no_profissional,usuario_id,area, microarea,ine, unidade, cnes, conn):
    cache_key = (usuario_id,area, microarea,ine, unidade, cnes)

    if cache_key in _equipe_cache:
        return _equipe_cache[cache_key]
    
    if getCliente() == 'brotas':
        if microarea == 100:
            microarea = None
    else:
        if area == 0:
            area = None
            
        # if microarea == 0: 
        if microarea == 0:
            microarea = None

    if ine is None or ine =='':
        whereIne = "AND atencao_basica_parametrizacao_area.numero_ine is null"
    else:
        whereIne = f"AND atencao_basica_parametrizacao_area.numero_ine like '%{ine}%'"


    query = f"""
        SELECT		atencao_basica_parametrizacao_equipe.id
        FROM			atencao_basica_parametrizacao_equipe
        LEFT JOIN		atencao_basica_parametrizacao_microarea 
        ON				atencao_basica_parametrizacao_equipe.microarea_id = atencao_basica_parametrizacao_microarea.id
        JOIN			atencao_basica_parametrizacao_area
        ON				atencao_basica_parametrizacao_equipe.area_id = atencao_basica_parametrizacao_area.id
        JOIN			cadastro_unidade 
        ON				atencao_basica_parametrizacao_equipe.unidade_id	= cadastro_unidade.id
        JOIN            atencao_basica_parametrizacao_equipe_usuario 
        on              atencao_basica_parametrizacao_equipe_usuario.equipe_id = atencao_basica_parametrizacao_equipe.id
        where			atencao_basica_parametrizacao_microarea.descricao {FieldsTreatments(microarea)} 
        and             atencao_basica_parametrizacao_area.descricao {FieldsTreatments(area)}
        and             atencao_basica_parametrizacao_equipe_usuario.usuario_id = {usuario_id}
        {whereIne}
        AND				(
                        cadastro_unidade.nome_fantasia = '{unidade}'
						OR cadastro_unidade.cnes = {cnes}
					    )
    """
    result = mysql(query, conn)
    if result and len(result) > 0:  
        equipe_id = result[0][0]
        _equipe_cache[cache_key] = equipe_id
        return equipe_id
    else:
        print('sem equipe')
        Logs.log_to_csv_equipe(no_profissional, area,microarea,ine, unidade)
        _equipe_cache[cache_key] = None
    return None
