class GestanteService:
    def gestante(gestante):
        if gestante is None:
            valor = None
        elif gestante == 0:
            valor = 0
        elif gestante == 1:
            valor = 1
        else:
            valor = None
        
        return valor
