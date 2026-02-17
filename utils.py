
import time

def isNumeric(value):
    if value is None:
        return False  # Retorna False se o valor for None
    try:
        int(value)  # Tenta converter para inteiro
        return True
    except ValueError:
        return False
                
def FieldsTreatments(value):
    if value is None or value == '':
        return 'is null'
    elif isinstance(value, str): 
        return f"='{value}'"
    else:  
        return f"={value}"
        

def loading_animation(stop_event):
    symbols = ['|', '/', '-', '\\']
    i = 0
    while not stop_event.is_set():
        print(f'\rProcessando... {symbols[i % len(symbols)]}', end='', flush=True)
        i += 1
        time.sleep(0.1)
    print('\rProcessamento concluído!')

def setCliente(cliente):
    global _cliente
    _cliente = cliente

def getCliente():
    return _cliente
    




