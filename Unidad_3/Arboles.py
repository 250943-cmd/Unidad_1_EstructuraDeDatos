import bisect

class Arboles_B:
    def __init__(self):
       
        self.guias = [10, 20, 30]
        
       
        self.hojas = [
            [(5, "Ana"), (8, "Luis")],         
            [(12, "Carlos"), (18, "Sofía")],     
            [(22, "Elena"), (25, "Jorge")],     
            [(31, "Marta"), (40, "Pedro")]       
        ]

    def buscar_rango(self, inicio, fin):
       
        indice_hoja = bisect.bisect_right(self.guias, inicio)
        resultados = []

        
        while indice_hoja < len(self.hojas):
            for id_usuario, nombre in self.hojas[indice_hoja]:
                if inicio <= id_usuario <= fin:
                    resultados.append((id_usuario, nombre))
                elif id_usuario > fin:

                    return resultados  
            indice_hoja += 1  
            
        return resultados


indice_bd = Arboles_B()
print(indice_bd.buscar_rango(15, 28))
