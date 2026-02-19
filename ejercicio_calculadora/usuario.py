class Usuario:
    def __init__(self, nombre, ID):
        self.nombre = nombre 
        self.ID = ID
        
    def get_nombre(self):
        return self.nombre
        
    def set_nombre(self,nombre):
        self.nombre = nombre
            
    def get_ID(self):
        return self.ID
    
    def get_cedula(self):
        return self.ID
            
    def set_ID(self,ID):
        self.ID = ID
                
    def mostrar_info(self):
        return f"usuario: {self.nombre}, ID: {self.ID}"
        
            