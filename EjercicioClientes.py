#se inicializa una lista donde se introduciran los datos de los clientes que iremos pidiendo al usuario

clientes = []

#Aqui se va a ir desarrollando los procedimientos y las funciones

# funciones para validar los datos que introducen los usuarios por consola

#En esta función se valida que el nif introducido sea el correcto. Debe tener 9 caracteres y digitos
# ademas de una letra mayuscula de las que aparecen en la variable de letras como una cadena de caracteres
# si todo es correcto devolvera el nif, sino devuelve false

def validar_nif(nif):
    letras = "TRWAGMYFPDXBNJZSQVHLCKE"

    # Verificar longitud y formato
    if len(nif) != 9 or not nif[:-1].isdigit() or not nif[-1].isalpha():
        return False

    numero = int(nif[:-1])
    letra = nif[-1].upper()
    letra_correcta = letras[numero % 23]

    return letra == letra_correcta

## aqui se comprueba si el telefono tiene nueve caracteres y si son digitos. en caso correcto devuelve el valor del telefono

def validar_telefono(telefono):
    if len(telefono)!=9 :
            return False
    if not telefono.isdigit():
            return False
    return telefono
# esta funcion valida el correo y para ello es importante que contenga el elemento @. En caso que no lo tenga devuelve false
#si es correcto devuelve el correo

def validar_correo(correo):
    if '@' not in correo:
        return False
    else:
        return correo

## en el caso de la fecha comprueba que tenga 10 caracteres y / ademas de que los dias y el mes sean correctos

def validar_fecha(fecha):
    if len(fecha) != 10:
        print("La fecha debe tener 10 caracteres")
        return False
    if fecha[2] != '/' or fecha[5] != '/':
        print("Formato incorrecto: faltan las barras")
        return False
    for x in range(0, 10):
        if x == 2 or x == 5:
            continue
        elif not fecha[x].isdigit():
            print("La fecha debe contener solo numeros")
            return False
    # -  se desglosa en dia,mes y año.
    dia = int(fecha[0:2])
    mes = int(fecha[3:5])
    if dia > 31:
        print("Formato dia incorrecto (> 31)")
        return False
    if mes < 1 or mes > 12:
        print("Formato mes incorrecto [1-12]")
        return False

    return fecha


# funciones que se llaman a través del menu

## la opcion 1 corresponde a agregar un nuevo cliente por tanto en esta funcion se pediran los datos al cliente y se guardaran
## en la lista de clientes. Esos datos son el NIF, nombre, apellido, direccion, correo, telefono, si es habitual o no y la fecha de alta.
## tambien se controlan los errores pero, tal y como se dice en el enunciado del texto, no se usan las excepciones sino se intentan controlar
## mediante condicionales y bucles ademas de booleanos
def opcion1():
    print('opción 1: Agregar cliente')
    print()
    ## variables boolean para controlar los errores
    errorNif = True
    errorTelef = True
    errorCorreo= True
    error= True
    errorFecha=True
    ## Se inicializan algunas variables que necesitaremos mas adelante
    habitual= False
    nif=""
    telefono=""
    correo=""
    fecha=""
    ## aqui pedimos el nif del cliente. el error se controlará mediante un bucle while. en caso de que
    ## el nif tenga un error el bucle seguirá pidiendo al cliente el dato correcto. la validación se produce
    ## mediante la llamada de la funcion validar_nif
    while errorNif== True:
        nif = input("Introduce el NIF del cliente: ")
        if validar_nif(nif):
            errorNif=False
        else:
            print("NIF no válido. Intenta de nuevo.")
            errorNif=True
## se pide el nombre el apellido y la dirección
    nombre=input("Introduce nombre del cliente: ")
    apellido= input("Introduce el apellido del cliente: ")
    direccion= input("Introduce la dirección del cliente: ")
##se pide el telefono y se comprueban que no hayan errores mediante el llamado a la funcion validar_telefono. En caso
## de que haya errores tendremos el bucle while que repetira la pregunta para que el usuario introduzca el valor correcto
    while errorTelef== True:
        telefono = input("Introduce el telefono del cliente: ")
        if validar_telefono(telefono):
            errorTelef=False
        else:
            print("El telefono no es válido. Intentalo de nuevo")
            errorTelef=True
## mismo procedimiento para el correo
    while errorCorreo== True:
        correo = input("Introduce el correo del cliente: ")
        if validar_correo(correo):
            errorCorreo=False
        else:
            print("El correo no es válido. Intentalo de nuevo")
            errorCorreo=True
## misma forma de cotrolar los errores para el cliente habitual. en este caso la respuesta es si o no. en caso de si sera true
## en caso de no sera false
    while error == True:
        cliHabitual = input('¿Es un cliente habitual? si/no: ')
        if cliHabitual.lower()=='si':
             habitual = True
             error= False
        elif cliHabitual.lower()=='no':
             habitual= False
             error= False
        else:
            print("Debes introducir si/no")
            error= True
## mismo procedimiento para controlar las fechas. se evita el uso de excepciones
    while errorFecha == True:
        fecha = input("Introduce la fecha de alta del cliente: ")
        if validar_fecha(fecha):
            errorFecha = False
        else:
            print("la fecha no es válido. Intentalo de nuevo")
            errorFecha = True
## se introducen los datos recogidos en la lista de clientes y se imprime un mensaje para el usuario
    clientes.append({'nif':nif,'nombre': nombre,'apellido':apellido,'direccion':direccion,'telefono':telefono,'correo':correo,'habitual':habitual,'fecha':fecha})
    print('Cliente agregado con éxito')

## la opcion 2 correspondera a eliminar un cliente
## pedimos al usuario el nif y si existe en la lista se borra si no existe imprimimos un mensaje y controlamos esto mediante condicionales
def opcion2():
    print('opción 2: Eliminar cliente')
    print()
    nif = input("introduce el nif del cliente : ")
    eliminado = False
    for c in clientes:
        if nif == c['nif']:
            clientes.remove(c)
            eliminado = True
        else:
            eliminado = False
    if eliminado:
        print("Cliente eliminado")
    else:
        print("El nif del cliente no se encuentra")

## la opcion 3 corresponde a mostrar un cliente. Pedimos al usuario el nif del cliente y comprobamos si se encuentra o no en la lista.
## se va a controlar mediante condicionales. En caso de que exista el cliente se mostraran todos sus datos por pantalla
def opcion3():
    print('opción 3: Mostrar cliente')
    print()
    nif = input("introduce el nif del cliente : ")
    unCliente=[]
    for c in clientes:
        if nif == c['nif']:
           unCliente.append(c)

    if unCliente:
        print("__________ DATOS DEL CLIENTE __________")
        for c in unCliente:
            print(c['nombre'], c['apellido'], c["direccion"], c['telefono'], c['correo'], c['fecha'])
    else:
        print("El nif del cliente no se encuentra")


## aqui lostamos todos los clientes. En caso de que la lista se encuentre vacía mostraremos un mensaje para avisar que no hay
## clientes registrados. En caso de que existan mostramos el nif y el nombre de todos los clientes.
def opcion4():
    print('opción 4: Listar todos los clientes')
    print()
    if clientes:
        print('______ LISTA CLIENTES ______')
        for c in clientes:
            print("NIF: ",c['nif']," Nombre: ",c["nombre"])
    else:
        print("No hay clientes registrados por el momento")

## aqui se mostraran solo los clientes habituales que anteriormente lo guardamos con el valos boolean true.
def opcion5():
    print('Desde opción 5: Listar clientes habituales')
    print()
    cliHabituales=[]
    if clientes:
        for c in clientes:
            if c['habitual'] == True:
                cliHabituales.append(c)

        if cliHabituales :
            print('______ LISTA CLIENTES HABITUALES______')
            for c in cliHabituales:
                print("NIF: ", c['nif'], " Nombre: ", c["nombre"])
        else:
            print("No existen clientes habituales por el momento")
    else:
        print("No hay clientes registrados por el momento")

## esta funcion devolvera un valor boolean true para salir del menu
def opcion6():
    print('Saliendo del menú')
    return True

# funcion del menu desde donde se iran llamando las distintas opciones. el bucle se ira repitindo mientras salir sea igual a False
def menu():
    salir = False
    while not (salir):
        print('______ MENU ______')
        print()
        print("1. Opción 1: agregar cliente \n"
              "2. Opción 2: eliminar cliente \n"
              "3. Opción 3: mostrar cliente \n"
              "4. Opción 4: listar todos los clientes \n"
              "5. Opción 5: listar clientes habituales \n"
              "6. Salir \n     ")
    ## pedimos una de las opciones al usuario
        op = int(input('Seleccione una opción: '))
    ## aqui se hace la llamada a las diferentes funciones y procedimientos
        if op == 1:
            opcion1()
        elif op == 2:
            opcion2()
        elif op == 3:
            opcion3()
        elif op == 4:
            opcion4()
        elif op == 5:
            opcion5()
        elif op == 6:
            salir = opcion6() ## al pulsar salir la funcion nos devuelve un true y salimos del bucle
        else:
            ## en caso de pulsar cualquier tecla distinto el bucle se repite y de esta forma se controla el error
            print()
            print('Debe seleccionar una opción de 1 a 6')
            print()

menu()