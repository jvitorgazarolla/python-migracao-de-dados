
import mariadb
import fdb
import json
import logging

from config.Logs import Logs
def ajuste_database_cliente(sistema, cliente):
    with open('../connections.json', 'r') as file:
        json_file = json.load(file)
        conexoes = json_file["conexoes"]

        conexoes[sistema]["database"] = conexoes[sistema]["database"].replace("CLIENTE", cliente)
        return create_connection(conexoes[sistema])
        
def create_connection(data):
    driver = data['driver']
    try:
        if driver == 'firebird':
            return fdb.connect(
                dsn=data['database'],
                user=data['username'],
                password=data['password'],
                charset='UTF8'
            )
        elif driver == 'mysql':
            return mariadb.connect(
                user=data['username'],
                password=data['password'],
                host=data['host'],
                database=data['database'],
                port=data['port']
            )
        elif data['driver'] == 'sigtap':
            return mariadb.connect(
                user=data['username'],
                password=data['password'],
                host=data['host'],
                database=data['database'],
                port=data['port']

            )
        else:
            raise ValueError("Tipo de banco de dados não suportado.")
        
    except Exception as e:
        print(f"Erro ao conectar ao banco de dados: {data['driver'], e} ")
        return None
    

    

def mysql(sql, conn): 
        try:

            cursor = conn.cursor()
            cursor.execute(sql)
            record = cursor.fetchall()
            return record
        except Exception as e:
            print(f"Erro ao executar a consulta: {sql} {e}")
            return None
        finally:
            cursor.close()
            # conn.close()
    
def firebird(sql, conn): 
    if conn:
        try:
            cursor = conn.cursor()
            cursor.execute(sql)
            # record = cursor.fetchall()
            columns = [desc[0] for desc in cursor.description]
            record = [dict(zip(columns, row)) for row in cursor.fetchall()]
            return record
        except Exception as e:
            print(f"Erro ao executar a consulta: {sql} {e}")
            return None
        finally:
            cursor.close()

            # conn.close()
def firebirdUpdate(sql, conn):
    if conn:
        try:
            cursor = conn.cursor()
            cursor.execute(sql)
            conn.commit()  # Confirma as alterações no banco de dados
            return True
        except Exception as e:
            print(f"Erro ao executar a atualização: {sql} - {e}")
            return False
        finally:
            cursor.close()
    else:
        print("Não foi possível estabelecer conexão com o banco de dados FIREBIRD.")
        return False

    
def execute_many_inserts(sql, data_list, conn):

        try:      
            cursor = conn.cursor()
            cursor.executemany(sql, data_list)
            # print('3500 Fichas inseridas com sucesso')
            conn.commit()  # Commit all insertions at once
        except Exception as e:
            for data in data_list:         
                print(f"Erro ao executar o insert: {data} - {e}")                    
        finally:
            cursor.close()

def execute_single_insert_cad_individual(sql, params, nome, nome_mae, data_nascimento, cpf, cns, unidade, area, microarea, nome_responsavel_cad, cbo,conn):
    try:
        cursor = conn.cursor()
        cursor.execute(sql, params)
        conn.commit()
        Logs.log_to_csv('PacientesInseridos.csv',nome, nome_mae, data_nascimento, cpf, cns, unidade, area, microarea, nome_responsavel_cad, cbo, '')
        return cursor.lastrowid  # Obtém o ID da última linha inserida
    except Exception as e:      
        Logs.log_to_csv('PacientesNaoInseridosLogs.csv',nome, nome_mae, data_nascimento, cpf, cns, unidade, area, microarea, nome_responsavel_cad, cbo, e)
    finally:
        cursor.close()

def execute_sigle_insert_return_id(sql, params, conn):
    try:
        cursor = conn.cursor()
        cursor.execute(sql, params)
        conn.commit()     
        return cursor.lastrowid  # Obtém o ID da última linha inserida
    except Exception as e:      
        print(e)
    finally:
        cursor.close()

def execute_single_insert(sql, params,conn):
    try:
        cursor = conn.cursor()
        cursor.execute(sql, params)
        conn.commit()

        return cursor.lastrowid  # Obtém o ID da última linha inserida
    except Exception as e:   
        return None       
    finally:
        cursor.close()

def mysqlUpdate(sql, conn):
    if conn:
        try:
            cursor = conn.cursor()
            cursor.execute(sql)
            conn.commit()  # Confirma as alterações no banco de dados
            print("Atualização realizada com sucesso!")
            return True
        except Exception as e:
            print(f"Erro ao executar a atualização: {sql} - {e}")
            return False
        finally:
            cursor.close()
    else:
        print("Não foi possível estabelecer conexão com o banco de dados MYSQL.")
        return False




