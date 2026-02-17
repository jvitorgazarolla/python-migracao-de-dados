import logging
import os
from datetime import datetime
from utils import getCliente
import csv
class Logs:
    loggers = {}

    @staticmethod
    def get_logger(file_name):
        if file_name not in Logs.loggers:
            logger = logging.getLogger(file_name)
            logger.setLevel(logging.INFO)

            handler = logging.FileHandler(f"{file_name}.txt", encoding="utf-8")
            handler.setFormatter(logging.Formatter('%(message)s'))

            logger.addHandler(handler)  # 🔧 Remove a verificação `hasHandlers()`

            Logs.loggers[file_name] = logger
        
        return Logs.loggers[file_name]

    @staticmethod
    def myLogs(file_name, data):
        logger = Logs.get_logger(file_name)
        logger.info(data)

        # 🔄 Força a gravação imediata no arquivo
        for handler in logger.handlers:
            handler.flush()


        
    def log_to_csv(filename, nome, nome_mae, data_nascimento, cpf, cns, unidade, area, microarea, nome_responsavel_cad, cbo, e):
        base_dir = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
        relatorios_dir = os.path.join(base_dir, 'logs')

        os.makedirs(relatorios_dir, exist_ok=True) 
        archive = os.path.join(relatorios_dir, f'{getCliente()} - {filename}')
        file_exists = os.path.isfile(archive)
        
        with open(archive, mode='a', newline='', encoding='utf-8') as file:
            writer = csv.writer(file, delimiter=';')
            if not file_exists:
                writer.writerow(["Nome", "Nome Mãe", "Data Nascimento", "CPF", "CNS", "Unidade", "Área", "Microárea", "Nome Responsável Cad", "CBO", "Erro"])
                # writer.writerow(["Paciente","Usuário", "Unidade"])

            # writer.writerow([nome, nome_mae, data_nascimento, cpf, cns, unidade, area, microarea, nome_responsavel_cad, cbo ])
            writer.writerow([nome, nome_mae, data_nascimento, cpf, cns, unidade, area, microarea, nome_responsavel_cad, cbo, e])
    
    def log_to_csv_centro_custo(filename, cd_usuario_sistema_v1):
        base_dir = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
        relatorios_dir = os.path.join(base_dir, 'logs')

        os.makedirs(relatorios_dir, exist_ok=True) 
        archive = os.path.join(relatorios_dir, f'{getCliente()} - {filename}')
        file_exists = os.path.isfile(archive)
        
        with open(archive, mode='a', newline='', encoding='utf-8') as file:
            writer = csv.writer(file, delimiter=';')
            if not file_exists:
                writer.writerow([])
                # writer.writerow(["Paciente","Usuário", "Unidade"])

            # writer.writerow([nome, nome_mae, data_nascimento, cpf, cns, unidade, area, microarea, nome_responsavel_cad, cbo ])
            writer.writerow([cd_usuario_sistema_v1])

    def log_to_csv_equipe(no_profissional, area, microarea,ine,unidade):
        
        base_dir = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))

        relatorios_dir = os.path.join(base_dir, 'relatorios')

        os.makedirs(relatorios_dir, exist_ok=True) 

        filename = os.path.join(relatorios_dir, f'{getCliente()}_DE-PARA.csv')
        file_exists = os.path.isfile(filename)
        with open(filename, mode='a', newline='', encoding='utf-8') as file:
            writer = csv.writer(file, delimiter=';')
            if not file_exists:
                writer.writerow(["DE_PROFISSIONAL", "DE_AREA", "DE_MICROAREA", "DE_INE", "DE_UNIDADE", "FICHA", "PARA_PROFISSIONAL", "PARA_AREA", "PARA_MICROAREA", "PARA_INE", "PARA_UNIDADE"])         
            writer.writerow([no_profissional, area, microarea,ine.lstrip('0'),unidade, 'INDIVIDUAL'])
