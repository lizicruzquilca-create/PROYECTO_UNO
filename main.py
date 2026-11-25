# ejecicio 1
from src.operaciones.suma import sumar
from src.operaciones.resta import restar
from src.utilidades.mayor_que import verificar_edad
from src.utilidades.contar_vocales import contar_vocales

print("La suma es: ", sumar(2,3))
print("La resta es: ", restar(8,2))
print("La persona es: ", verificar_edad(15))
print("El total de vocales es: ",contar_vocales("Eiden"))