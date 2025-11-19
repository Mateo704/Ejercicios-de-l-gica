def inicio():
    print("------------------\n1.Registrar horas laboradas\n2.Salir\n------------------")
    opcion=(validacion(int,2))
    if opcion==1:
        registrar_horas()

def validacion(tipo,rango=None):

    while True:
        try:
            variable=(tipo(input("Digite una opción: ")))
        except:
            ValueError
            print("Por favor Digite una opción valida")
        if  rango!=None:
            rangos=list(range(1,(rango+1)))
            print(rangos)
            try:
                if variable in rangos:
                    break
                else:
                    print("Digite un valoor valido")
            except:
                ValueError
                print("Digite un valor valido")
    return variable
def registrar_horas():
    horas=validacion(int)
    print(horas)       
inicio()