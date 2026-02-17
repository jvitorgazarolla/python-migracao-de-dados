
from v1.queries import getDadosCadIndividual
from service.CadastroIndividualService import CadastroIndividualService
from config.database import create_connection, ajuste_database_cliente
from datetime import datetime
from utils import setCliente
def start():
    # inicio 11:58
    inicio = datetime.now()
    cliente = input("Digite o nome do cliente: ")
    
    connV1 = ajuste_database_cliente('v1', cliente)  
    connV2 =  ajuste_database_cliente('v2', cliente)  
    connSigtap =  ajuste_database_cliente('sigtap', 'sigtap') 
    setCliente(cliente) 
    CadastroIndividualService.insert(getDadosCadIndividual(connV1), connV2, connSigtap, connV1)      
    fim = datetime.now()
    print(f"Fim da execução: {fim.strftime('%d/%m/%Y %H:%M:%S')}")
    print(f"Tempo total: {fim - inicio}")

start()






 