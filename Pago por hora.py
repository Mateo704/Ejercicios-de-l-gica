def inicio():
    opciones=("1.Registrar horas laboradas","2.Registrar pago por hora","3.Calcular Ganado en un Dia","4.Salir")
    print("-------------------------------------")
    for i in opciones:
        print(i)
    print("-------------------------------------")
    items=contador(opciones)
    opcion=(validacion(int,items))
    if opcion==1:
        
        horas=registrar_horas()
    
def contador(options):
    contador=0
    for i in options:
        contador=contador+1
    return contador
def validacion(tipo,rango=None):
    
    while True:
        try:
            variable=(tipo(input("Digite una opción: ")))
            if  rango!=None:
                if variable in range(1,(rango+1)):
                    break
                else:
                    print("Digite un valoor valido")
            else:
                break
        except ValueError:
            print("Por favor Digite una opción valida")     
    return variable
def registrar_horas():
    valor=validacion(int)       
    print(valor)
    return valor


inicio()
