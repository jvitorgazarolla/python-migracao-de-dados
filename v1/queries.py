
from config.database import firebird, firebirdUpdate

def getDadosCadIndividual(conn):
    query = f"""
        SELECT      DISTINCT
                    SC.CD_DOMICILIO,
                    SC.NO_USUARIO,
                    SC.NO_MAE,
                    SC.DT_NASCIMENTO,
                    SC.NR_CPF,
                    SC.NR_CNS,
                    US.NO_USUARIO_SISTEMA,         
                    SC.CD_USUARIO_SUS,
                    ACI.DT_CADASTRO AS RESPONSAVEL_DATA,
                    SC.CIDADAO_ID,
                    'FALTANDO' AS EXPORTACAO_ID,
                    ACI.UUID_FICHA,
                    'FALTANDO' AS USUARIO_EXPORTACAO_ID,
                    ACI.DT_EXPORTACAO AS DATA_HORA_EXPORTACAO,
                    SC.CIDADAO_ID AS PACIENTE_ID,
                    ACI.ID_PROFISSIONAL_RESPONSAVEL AS USUARIO_ID,
                    AA.AREA,
                    AM.MICROAREA,
                    AA.INE,
                    trim(CD.NO_FANTASIA) as NO_FANTASIA,
                    CD.NR_CNES,
                    ACI.CBO_PROFISSIONAL AS CBO,
                    ACI.DT_CADASTRO AS DATA_USUARIO_RESPONSAVEL,
                    CASE
                        WHEN ACI.FL_RESPONSAVEL_FAMILIAR = 1 THEN '1'
                        ELSE '0'
                    END AS RESPONSAVEL,
                    (
                        SELECT      SC.CIDADAO_ID
                        FROM        SUS_COMPLEMENTO SC
                        WHERE       SC.CD_USUARIO_SUS = ACI.CD_RESPONSAVEL_FAMILIAR
                    )AS RESPONSAVEL_CIDADAO_ID,
                    ACI.RENDA_MENSAL,
                    ACI.PARENTESCO AS PARENTESCO_RESPONSAVEL_ID,
                    ACI.OCUPACAO AS OCUPACAO_ID ,
                    ACI.CURSO AS CURSO_ID,
                    CASE
                        WHEN ACI.FREQUENTA_ESCOLA IS NULL THEN 0
                        WHEN ACI.FREQUENTA_ESCOLA = 1 THEN 1
                        ELSE 0
                    END AS FREQUENTA_ESCOLA_CRECHE,
                    CASE
                        WHEN ACI.SITUACAO_MERCADO = 10 THEN 9
                        WHEN ACI.SITUACAO_MERCADO = 9  THEN 10
                    ELSE ACI.SITUACAO_MERCADO
                    END AS  SITUACAO_MERCADO_TRABALHO_ID,
                    CASE
                        WHEN ACI.CUIDADOR_TRAD IS NULL THEN 0
                        WHEN ACI.CUIDADOR_TRAD = 1  THEN 1
                        ELSE  0 END
                    AS  FREQUENTA_CUIDADOR_TRADICIONAL,
                    CASE
                        WHEN ACI.CRUPO_COMUNITARIO IS NULL THEN 0
                        WHEN ACI.CRUPO_COMUNITARIO = 1  THEN 1
                        ELSE  0 END
                    AS  PARTICIPA_GRUPO_COMUNITARIO,
                    ACI.CRIANCAS_ADULTO,
                    ACI.CRIANCAS_OUTRAS_CRIANCAS,
                    ACI.CRIANCAS_ADOLESCENTE,
                    ACI.CRIANCAS_SOZINHA,
                    ACI.CRIANCAS_CRECHE,
                    ACI.CRIANCAS_OUTRO,
                    CASE
                        WHEN ACI.PL_SAUDE_PRIVADO IS NULL THEN 0
                        WHEN ACI.PL_SAUDE_PRIVADO = 1  THEN 1
                        ELSE  0 END
                    AS  PLANO_SAUDE,
                    CASE
                        WHEN ACI.COMUNIDADE_TRADICIONAL IS NULL THEN 0
                        WHEN ACI.COMUNIDADE_TRADICIONAL = 1  THEN 1
                        ELSE  0 END
                    AS  COMUNIDADE_TRADICIONAL,
                    (
                        SELECT      AOPCT.DESCRICAO
                        FROM        ATB_OPCS_COMUNIDADE_TRADICIONAL AOPCT
                        WHERE       AOPCT.ID = ACI.COMUNIDADE_TRADICIONAL_COD
                    )AS COMUNIDADE_TRADICIONAL_ID,
                    
                    CASE
                        WHEN ACI.ORIENTACAO_SEXUAL IS NULL THEN 0
                        WHEN ACI.ORIENTACAO_SEXUAL = 1  THEN 0
                        ELSE  1 END
                    AS  ORIENTACAO_SEXUAL,
                    CASE ACI.ORIENTACAO_SEXUAL
                        WHEN '2' THEN '1'
                        WHEN '4' THEN '3'
                        WHEN '5' THEN '5'
                        WHEN '6' THEN '6'
                        WHEN '7' THEN '7'
                        WHEN '8' THEN '4'
                        WHEN '9' THEN '8'
                        ELSE NULL
                    END ORIENTACAO_SEXUAL_ID,
                    CASE ACI.IDENTIDADE_GENERO
                        WHEN '1' THEN '4'
                        WHEN '2' THEN '1'
                        WHEN '3' THEN '2'
                        WHEN '4' THEN '3'
                        WHEN '5' THEN '4'
                        WHEN '6' THEN '5'
                        WHEN '7' THEN '6'
                        WHEN '8' THEN '7'
                    END  AS IDENTIDADE_GENERO,  
                    ACI.SAIDA_MOTIVO AS SAIDA_CIDADAO_ID,        
                    ACI.SAIDA_DATA as MOTIVO_SAIDA_DATA,


                    CASE
                        WHEN ACI.RECUSADO = 1 THEN '1'
                        ELSE '0'
                    END AS RECUSA_CADASTRO,

                    CASE
                        WHEN SC.IN_SEXO = 'F' THEN
                            CASE
                                WHEN ACI.GESTANTE = 1 THEN '1'
                                WHEN ACI.GESTANTE = 2 THEN '0'
                            END
                        ELSE NULL
                    END AS GESTANTE,
                    ACI.MATERNIDADE_REFERENCIA,
                    ACI.PESO PESO_ID,

                    CASE
                            WHEN ACI.FUMANTE = 1 THEN '1'
                            ELSE '0'
                    END AS FUMANTE,
                    CASE
                            WHEN ACI.USA_ALCOOL = 1 THEN '1'
                            ELSE '0'
                    END AS USA_ALCOOL,

                    CASE
                            WHEN ACI.OUTRAS_DROGAS = 1 THEN '1'
                            ELSE '0'
                    END AS OUTRAS_DROGAS,
                        CASE
                            WHEN ACI.HIPERTENSAO = 1 THEN '1'
                            ELSE '0'
                        END AS HIPERTENSAO,

                    CASE
                        WHEN ACI.DIABETES = 1 THEN '1'
                        ELSE '0'
                    END AS DIABETES,
            
                    CASE
                        WHEN ACI.AVC_DERRAME = 1 THEN '1'
                        ELSE '0'
                    END AS AVC_DERRAME,

                    CASE
                        WHEN ACI.INFARTO = 1 THEN '1'
                        ELSE '0'
                    END AS INFARTO,

                    CASE
                        WHEN ACI.HANSENIASE = 1 THEN '1'
                        ELSE '0'
                    END AS HANSENIASE,

                    CASE
                        WHEN ACI.TUBERCULOSE = 1 THEN '1'
                        ELSE '0'
                    END AS TUBERCULOSE,

                    CASE
                        WHEN ACI.CANCER = 1 THEN '1'
                        ELSE '0'
                    END AS CANCER,

                    CASE
                        WHEN ACI.FIBROMIALGIA = 1 THEN '1'
                        ELSE '0'
                    END AS FIBROMIALGIA,

                    CASE
                        WHEN ACI.TRANSTORNO_ESPECTRO_AUTISTA = 1 THEN '1'
                        ELSE '0'
                    END AS TRANSTORNO_ESPECTRO_AUTISTA,


                    CASE
                        WHEN ACI.INTERNACAO_12_MESES = 1 THEN '1'
                        ELSE '0'
                    END AS INTERNACAO_12_MESES,

                    ACI.MOTIVO AS INTERNACAO_MOTIVO,
                    CASE
                        WHEN ACI.DOENCA_CARDIACA_POSSUI = 1 THEN '1'
                        ELSE '0'
                    END AS DOENCA_CARDIACA,
                    CASE 
                        WHEN ACI.DOENCA_CARDIACA_INSUFICIENCIA = 1 THEN 1
                        WHEN ACI.DOENCA_CARDIACA_OUTRA = 1 THEN 2
                        WHEN ACI.DOENCA_CARDIACA_NAO_SABE = 1 THEN 3
                        ELSE NULL
                    END AS DOENCA_CARDIACA_ID,

                    CASE
                        WHEN ACI.PROBLEMA_RINS_POSSUI = 1 THEN '1'
                        ELSE '0'
                    END AS PROBLEMAS_RINS,
                    
                    CASE
                        WHEN ACI.PROBLEMA_RINS_INSUFICIENCIA = 1 THEN 1
                        WHEN ACI.PROBLEMA_RINS_OUTRO = 1 THEN 2
                        WHEN ACI.PROBLEMA_RINS_NAO_SABE = 1 THEN 3
                        ELSE NULL
                    END AS PROBLEMA_RINS_ID,

                    CASE
                        WHEN ACI.DOENCA_RESP_POSSUI = 1 THEN '1'
                        ELSE '0'
                    END AS DOENCA_RESPIRATORIA,
                    CASE
                        WHEN ACI.DOENCA_RESP_ASMA = 1 THEN 1
                        WHEN ACI.DOENCA_RESP_DPOC_ENFISEMA = 1 THEN 2
                        WHEN ACI.DOENCA_RESP_OUTRA = 1 THEN 3
                        WHEN ACI.DOENCA_RESP_NAO_SABE = 1 THEN 4
                        ELSE NULL
                    END AS DOENCA_RESPIRATORIA_ID,

                    CASE
                        WHEN ACI.TEM_DEFICIENCIA = 1 THEN '1'
                        ELSE '0'
                    END AS DEFICIENTE,
                    CASE
                        WHEN ACI.DEF_AUDITIVA = 1 THEN 1
                        WHEN ACI.DEF_VISUAL = 1 THEN 2
                        WHEN ACI.DEF_INTELECTUAL = 1 THEN 3
                        WHEN ACI.DEF_FISICA = 1 THEN 4
                        WHEN ACI.DEF_OUTROS = 1 THEN 5
                        ELSE NULL 
                    END AS DEFICIENCIA_BASE_ID,       
                    CASE
                        WHEN ACI.TRATAM_INTERNACAO_PSIQUIATRICA = 1 THEN '1'
                        ELSE '0'
                    END AS TRATAMENTO_SAUDE_MENTAL,
                    
                    CASE
                        WHEN ACI.ACAMADO = 1 THEN '1'
                        ELSE '0'
                    END AS ACAMADO,
                    
                    CASE
                        WHEN ACI.DOMICILIADO = 1 THEN '1'
                        ELSE '0'
                    END AS DOMICILIADO,
                    
                    CASE
                        WHEN ACI.PLANTAS_MEDICINAIS = 1 THEN '1'
                        ELSE '0'
                    END AS PLANTAS_MEDICINAIS,
                    ACI.PLANTAS_QUAIS AS plantas_medicinais_quais,

                    CASE
                        WHEN ACI.PRATICAS_INTEGRATIVAS_COMPLEM = 1 THEN '1'
                        ELSE '0'
                    END AS PRATICAS_INTEGRATIVAS,
                    ACI.OUTRAS_COND_SAUDE AS outras_condicoes_primaria,
                    ACI.OUTRAS_COND_SAUDE_1 AS outras_condicoes_secundaria,
                    ACI.OUTRAS_COND_SAUDE_2 AS  outras_condicoes_terciaria,
                    case ACI.TEMPO_SITUACAO_RUA
                        WHEN  1 THEN NULL
                        WHEN  2 THEN 1
                        WHEN  3 THEN 2
                        WHEN  4 THEN 3
                        WHEN  5 THEN 4
                    END SITUACAO_RUA_ID ,
                    CASE
                        WHEN ACI.ACOMPANHADO_INSTITUICAO = 1 THEN '1'
                        ELSE '0'
                    END AS OUTRA_INSTITUICAO,
                    ACI.INSTITUICAO_QUAL AS OUTRA_INSTITUICAO_QUAL,
                    CASE
                        WHEN ACI.RECEBE_BENEFICIO = 1 THEN '1'
                        ELSE '0'
                    END AS RECEBE_BENEFICIO,

                    CASE
                        WHEN ACI.REFERENCIA_FAMILIAR = 1 THEN '1'
                        ELSE '0'
                    END AS REFERENCIA_FAMILIAR,

                    CASE
                        WHEN ACI.VISITA_FAMILIAR_FREQUENTE = 1 THEN '1'
                        ELSE '0'
                    END AS VISITA_FAMILIAR,
                    ACI.VISITA_FAMILIAR_PARENTESCO,
                    ACI.ALIMENTACAO_DIARIA AS ALIMENTACAO_DIARIA_ID,
                    CASE
                        WHEN ALIMENTOS_ACABARAM   = 2 THEN 0
                        WHEN ALIMENTOS_ACABARAM  = 1 THEN 1
                    END AS ALIMENTOS_ACABARAM,
                    CASE
                        WHEN COMEU_ALGUNS_ALIMENTOS   = 2 THEN 0
                        WHEN COMEU_ALGUNS_ALIMENTOS  = 1 THEN 1
                    END AS COMEU_ALGUNS_ALIMENTOS,            
                    CASE
                        WHEN ACI.HIGIENE_PESSOAL = 1 THEN '1'
                        ELSE '0'
                    END AS HIGIENE_PESSOAL,
                    SC.DT_OBITO,
                    ACI.CD_CAD_INDIVIDUAL
        FROM        ATB_CADASTRO_INDIVIDUAL ACI
        JOIN        SUS_COMPLEMENTO SC
        ON          ACI.ID_USUARIO = SC.CD_USUARIO_SUS
        JOIN        ATB_EQUIPE AE
        ON          AE.CD_EQUIPE = ACI.CD_EQUIPE
        JOIN        ATB_AREA AA
        ON          AA.ID_ATB_AREA = AE.ID_ATB_AREA
        LEFT JOIN   ATB_MICROAREA AM
        ON          AM.ID_ATB_MICROAREA = AE.ID_ATB_MICROAREA
        JOIN        CAD_DIVERSO CD
        ON          CD.CD_CAD_DIVERSO = AE.ID_UNIDADE
        JOIN        USUARIO_SISTEMA US
        ON          US.CD_USUARIO_SISTEMA = ACI.ID_PROFISSIONAL_RESPONSAVEL
        JOIN        USUARIO_ESPECIALIDADE UE
        ON          UE.CD_USUARIO_SISTEMA_ESPEC = US.CD_USUARIO_SISTEMA
        JOIN        CO_ESPECIALIDADEMEDICA CE
        ON          CE.ESM_CODIGO = UE.ESM_CODIGO
        WHERE       SC.CIDADAO_ID IS NOT NULL
        AND         ACI.ID_PROFISSIONAL_RESPONSAVEL IS NOT NULL
        --AND         US.NO_USUARIO_SISTEMA = 'PRISCILA MELLER FERREIRA'
        --AND         SC.NO_USUARIO =  'MARISE DA SILVA GOMES'
        ORDER BY    US.NO_USUARIO_SISTEMA

    """
    execute = firebird(query, conn)
    return execute

def update(CADASTRO_INDIVIDUAL_ID, CD_CAD_INDIVIDUAL, conn):
    query = f"""
        UPDATE      ATB_CADASTRO_INDIVIDUAL
        SET         ID_CAD_INDIVIDUAL_V2 = {CADASTRO_INDIVIDUAL_ID}
        WHERE       CD_CAD_INDIVIDUAL = {CD_CAD_INDIVIDUAL}
    """
    execute  = firebirdUpdate(query, conn)