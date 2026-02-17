from v2.queries import insertCadastroIndividual
from v1.queries import update
from service.CidadaoService import getPacienteId, getCidadaoId, getComunidadeTradicionalId
from service.UsuarioService import getUsuarioId, getUsuarioOcupacaoId
from service.EquipeService import getEquipeId
from service.OcupacaoService import getOcupacaoId
# from service.ObitoService import ObitoService
from service.CidadaoService import getDomicilioId, updateDomicilio
from service.FormatDateService import FormatDateService
from service.PacienteResponsavelService import PacienteResponsavel
from service.DoencasAndProblemasService import DoencasAndProblemasService
from service.LotacaoService import LotacaoService
from service.CentroCustoService import CentroCustoService
from service.CadPacienteCondSaudeService import CadPacienteCondSaudeService
from service.CadPacienteInformacaoSocialService import CadPacienteInformacaoSocialService
from service.CadCidadaoFatorRisco import CadCidadaoFatorRisco
from service.AtencaoBasicaExportacao import AtencaoBasicaExportacaoService
from service.CadastroPacienteAcompInfantilService import CadastroPacienteAcompInfantilService
from service.GestanteService import GestanteService

from config.builds import build_insert_query
from config.database import execute_single_insert, mysqlUpdate,execute_single_insert_cad_individual, mysql
from config.Logs import Logs
from datetime import datetime
from utils import isNumeric
import logging

class CadastroIndividualService:

    def find(paciente_id,conn):
        query = f"""
                select      *
                from        atencao_basica_cadastro_individual
                where       paciente_id = {paciente_id}
        """
        result = mysql(query, conn)
        if result and len(result) > 0:
            return result[0][0]      
        return 0
    
    def insert(data, conn, connSigtap, connV1):
            for request in data:
                usuario_id = getUsuarioId(request['USUARIO_ID'], conn)
                equipe_id = getEquipeId(request['NO_USUARIO_SISTEMA'], usuario_id,request['AREA'], request['MICROAREA'], request['INE'].lstrip('0'), request['NO_FANTASIA'], request['NR_CNES'],conn)
                usuario_exportacao_id = AtencaoBasicaExportacaoService.findUsuarioExportacaoId(conn) or 1 
                cidadao_id =  getCidadaoId(request['CIDADAO_ID'], conn)
                paciente_id = getPacienteId(cidadao_id, conn)
                usuario_ocupacao_id = getOcupacaoId(request['CBO'], connSigtap)
                comunidade_tradicional_id = getComunidadeTradicionalId(request['COMUNIDADE_TRADICIONAL_ID'], conn)
                data_hora_exportacao = FormatDateService.format_date(request['DATA_HORA_EXPORTACAO'])
                data_usuario_responsavel = FormatDateService.format_date(request['DATA_USUARIO_RESPONSAVEL'])
                lotacao_id = LotacaoService.insert(request, usuario_id, conn)
                centro_custo_id = CentroCustoService.find(usuario_id, (request['NO_FANTASIA']).strip(), request['USUARIO_ID'], conn)
                # continue
                data_atual = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                exportacao_id = AtencaoBasicaExportacaoService.insert(request['UUID_FICHA'], data_atual, conn)

                if CadastroIndividualService.find(paciente_id,conn):
                    continue

                if paciente_id is None:
                    continue

                if comunidade_tradicional_id:
                    comunidade_tradicional = 1
                else:
                    comunidade_tradicional = 0   

        
                if request['CD_DOMICILIO'] is not None:
                    if request['RESPONSAVEL'] == '0' :
                        responsavel_cidadao_id = getCidadaoId(request['RESPONSAVEL_CIDADAO_ID'], conn)
                    else:
                        responsavel_cidadao_id = None
                else:
                    responsavel_cidadao_id =  None


                params = {
                    'exportacao_id':exportacao_id,
                    'uuid_ficha': request['UUID_FICHA'],
                    'usuario_exportacao_id': usuario_exportacao_id,
                    'paciente_id': paciente_id,
                    'data_hora_exportacao': data_hora_exportacao,
                    'usuario_id': usuario_id,
                    'equipe_id': equipe_id,
                    'usuario_ocupacao_id': usuario_ocupacao_id,
                    'data_usuario_responsavel': data_usuario_responsavel,
                    'responsavel': request['RESPONSAVEL'],
                    'responsavel_cidadao_id': responsavel_cidadao_id,
                    'renda_mensal' : request['RENDA_MENSAL'],
                    'curso_id':  request['CURSO_ID'],
                    'frequenta_escola_creche':request['FREQUENTA_ESCOLA_CRECHE'],
                    'situacao_mercado_trabalho_id': request['SITUACAO_MERCADO_TRABALHO_ID'],
                    'frequenta_cuidador_tradicional':request['FREQUENTA_CUIDADOR_TRADICIONAL'],
                    'participa_grupo_comunitario':request['PARTICIPA_GRUPO_COMUNITARIO'],
                    'plano_saude': request['PLANO_SAUDE'],
                    'comunidade_tradicional': comunidade_tradicional,
                    'comunidade_tradicional_id': comunidade_tradicional_id,
                    'orientacao_sexual':request['ORIENTACAO_SEXUAL'],
                    'orientacao_sexual_id':request['ORIENTACAO_SEXUAL_ID'],
                    'identidade_genero':request['IDENTIDADE_GENERO'],
                    'deficiente':request['DEFICIENTE'],
                    'saida_cidadao_id': request['SAIDA_CIDADAO_ID'],
                    'recusa_cadastro': request['RECUSA_CADASTRO'],
                    'fumante':request['FUMANTE'],
                    'usa_alcool':request['USA_ALCOOL'] ,
                    'outras_drogas':request['OUTRAS_DROGAS'],
                    'hipertensao': request['HIPERTENSAO'],
                    'diabetes':request['DIABETES'],
                    'avc_derrame':request['AVC_DERRAME'],
                    'infarto':request['INFARTO'],
                    'hanseniase':request['HANSENIASE'] ,
                    'tuberculose':request['TUBERCULOSE'],
                    'cancer':request['CANCER'] ,
                    'fibromialgia':request['FIBROMIALGIA'],
                    'gestante': None if request.get('GESTANTE') in (None, '', 'null') else int(request.get('GESTANTE')),
                    'transtorno_espectro_autista':request['TRANSTORNO_ESPECTRO_AUTISTA'] ,
                    'internacao':request['INTERNACAO_12_MESES'],
                    'doenca_cardiaca':request['DOENCA_CARDIACA'],
                    'problemas_rins':request['PROBLEMAS_RINS'] ,
                    'doenca_respiratoria':request['DOENCA_RESPIRATORIA'] ,
                    'tratamento_saude_mental':request['TRATAMENTO_SAUDE_MENTAL'],
                    'acamado':request['ACAMADO'] ,
                    'domiciliado':request['DOMICILIADO'] ,
                    'plantas_medicinais':request['PLANTAS_MEDICINAIS'],
                    'praticas_integrativas':request['PRATICAS_INTEGRATIVAS'],
                    'outra_instituicao': request['OUTRA_INSTITUICAO'],
                    'recebe_beneficio':request['RECEBE_BENEFICIO'],
                    'referencia_familiar': request['REFERENCIA_FAMILIAR'],
                    'visita_familiar':request['VISITA_FAMILIAR'],
                    'higiene_pessoal':request['HIGIENE_PESSOAL'],
                    'parentesco_responsavel_id': request['PARENTESCO_RESPONSAVEL_ID'],
                    'saida_cidadao_id':request['SAIDA_CIDADAO_ID'],
                    'motivo_saida_data': request['MOTIVO_SAIDA_DATA'],
                    'maternidade_referencia': request['MATERNIDADE_REFERENCIA'],
                    'peso_id': request['PESO_ID'] if request['PESO_ID'] is not None else None,
                    'internacao_motivo':request['INTERNACAO_MOTIVO'],
                    'plantas_medicinais_quais': request['PLANTAS_MEDICINAIS_QUAIS'],
                    'outras_condicoes_primaria':request['OUTRAS_CONDICOES_PRIMARIA'],
                    'outras_condicoes_secundaria':request['OUTRAS_CONDICOES_SECUNDARIA'],
                    'outras_condicoes_terciaria':request['OUTRAS_CONDICOES_TERCIARIA'],
                    'situacao_rua_id': request['SITUACAO_RUA_ID'],
                    'outra_instituicao_quais':request['OUTRA_INSTITUICAO_QUAL'],
                    'alimentacao_diaria_id':request['ALIMENTACAO_DIARIA_ID'] or 3,
                    'alimentos_acabaram': request['ALIMENTOS_ACABARAM'],
                    'comeu_alguns_alimentos': request['COMEU_ALGUNS_ALIMENTOS'],
                    'created_at':data_atual,
                    'updated_at':data_atual,
                    'created_lotacao_id': lotacao_id,
                    'created_centro_custo_id': centro_custo_id,
                    'updated_lotacao_id':lotacao_id,
                    'updated_centro_custo_id': centro_custo_id,
                }

                fields = list(params.keys())
                
                if usuario_id:
                    PacienteResponsavel.insert(params,conn)
                        
                cadastro_individual_id = execute_single_insert_cad_individual(build_insert_query(params,fields,'atencao_basica_cadastro_individual'), params, request['NO_USUARIO'], request['NO_MAE'], request['DT_NASCIMENTO'], request['NR_CPF'], request['NR_CNS'], request['NO_FANTASIA'], request['AREA'], request['MICROAREA'], request['NO_USUARIO_SISTEMA'], request['CBO'], conn)
                
                
                if cadastro_individual_id:
                    CadPacienteCondSaudeService.insert(params, request['PROBLEMA_RINS_ID'],request['DOENCA_RESPIRATORIA_ID'], request['DOENCA_CARDIACA_ID'], conn)
                    idCadPacienteInformacaoSocialService = CadPacienteInformacaoSocialService.insert(params, conn)
                    CadCidadaoFatorRisco.insert(cidadao_id, params, conn) 
                    params['paciente_informacao_social_id'] = idCadPacienteInformacaoSocialService
                    CadastroPacienteAcompInfantilService.insert(cadastro_individual_id,params, request, conn)

                if request['DOENCA_CARDIACA_ID']:
                    DoencasAndProblemasService.doencaCardiaca(cadastro_individual_id, request['DOENCA_CARDIACA_ID'], conn)
                if request['PROBLEMA_RINS_ID']:
                    DoencasAndProblemasService.ProblemaRins(cadastro_individual_id, request['PROBLEMA_RINS_ID'], conn)
                if request['DOENCA_RESPIRATORIA_ID']:
                    DoencasAndProblemasService.doencaRespiratoria(cadastro_individual_id, request['DOENCA_RESPIRATORIA_ID'], conn)
                if request['DEFICIENCIA_BASE_ID']:
                    DoencasAndProblemasService.deficienciaBase(cadastro_individual_id,request['DEFICIENCIA_BASE_ID'],conn),   
                # if request['SAIDA_CIDADAO_ID'] == 1:
                    # ObitoService.insert(cidadao_id,request['DT_OBITO'],conn)     



        

    
    
            
        
        