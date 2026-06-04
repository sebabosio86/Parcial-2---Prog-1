''' 
Examen parcial N.2

UNIVERSIDAD: UTN Facultad San Nicolás
CARRERA: Tecnicatura Universitaria en Programación a Distancia
CÁTEDRA: Programación I

AÑO: 2026

Alumno: Sebastián Ezequiel Bosio 
Comisión: 17

DESCRIPCIÓN:
Aplicación para control de stock de ferretería.
Se podrán cargar nuevos productos con sus nombres y cantidades y almacenarlos en una lista de diccionarios (una por cada producto).
El programa contará con un menú de opciones para realizar las siguientes acciones:
1. Carga de herramientas con existencias iniciales
2. Visualización de inventario
3. Consulta de stock
4. Reporte de agotados
5. Alta de nuevo producto
6. Actualización de stock (Venta/Ingreso)
7. Salir

'''

#####################################################################################################################
# Declaración de FUNCIONES PRINCIPALES
#####################################################################################################################

# Mostrar menú principal y validar la opción seleccionada por el usuario. Luego invocar a la función correspondiente a cada opción.
def programa_principal():

    while True:

        print("\n--- MENÚ PRINCIPAL ---\n")
        print("1. Carga de herramientas con existencias iniciales")
        print("2. Visualización de inventario")
        print("3. Consulta de stock")
        print("4. Reporte de agotados")
        print("5. Alta de nuevo producto")
        print("6. Actualización de stock (Venta/Ingreso)")
        print("7. Salir\n")

        # Ingresar opcion y validar
        while True:

            try:
                opcion =int(input("Opción: "))  # Usuario ingresa la ocpión del menú

                # Si está dentro del rango válido pasa al siguiente bloque
                if 1 <= opcion <= 7:  
                    break
                
                # Si está fuera de rango se repite el bucle
                else:  
                    print(f"\nERROR. Ingrese un valor entre 1 y 7.")
            
            # Si el valor ingresado no es un número válido muetra un error.
            except ValueError:  
                print(f"\nERROR: Debe ingresar un numero entre 1 y 7.")
        
        # Accede a la función correspondiente de acuerdo a la opción seleccionada por el usuario.
        if opcion == 1:
            # Se invoca a la función para cargar herramientas.
            carga_herramientas()

        elif opcion == 2:
            # Se invoca a la función para visualizar el inventario
            visualizar_inventario()

        elif opcion == 3:  
            # Se invoca a la función para consultar el stock
            consultar_stock()

        elif opcion == 4:
            # Se invoca a la función para 
            informe_agotados()

        elif opcion == 5:
            # Invoca la función para alta de nuevo producto
            alta_producto()
            
        elif opcion == 6:
            # Invoca a la función para actualizar el stock
            actualizar_stock()

        else:
            # Opción salir del programa
            print("\nSaliendo del sistema")
            print("Hasta la próxima")
            return


#######################################

# Carga inicial de herramientas (Opción 1 del menú)
def carga_herramientas():

    # Si ya existen elementos cargados en el inventario se muestra un mensaje y sale de la función
    if len(inventario) > 0:
        print("\nYa se realizó la carga inicial de herramientas.")
        print("Para ingresar más herramientas al sistema hágalo desde la opción 5 del menú principal.")
        input("\nPresione ENTER para continuar")
        return
    
    print("\n--- CARGA DE HERRAMIENTAS CON EXISTENCIAS INICIALES ---")

    # Se pide al usuario cantidad de herramientas a incorporar al sistema y validación del número
    cantidad_herramientas = ingresar_int_positivo("\nCantidad de herramientas nuevas que desea cargar al inventario: ", 1)

    # ciclo para ingreso de cada herramientas y sus cantidades al inventario
    for i in range(0, cantidad_herramientas):
        print(f"\nIngreso N°{i+1} de {cantidad_herramientas}:")

        while True:

            try:
                #Se solicita el nombre de la herramienta que el usuario desea ingresar al inventario
                nombre_herramienta = validar_nombre("Nombre herramienta: ")

                # valida si el producto ya existe invocando a la función que corresponde. Caso afirmativo devuelve True
                if validar_si_existe(nombre_herramienta):
                    raise ValueError(f"ERROR: La herramienta -{nombre_herramienta}- ya pertenece al inventario.")

                # Si el producto no se encuentra en el inventario se sale del bucle
                else:
                    break

            # Muestra el error
            except ValueError as error:
                print(f"ERROR: {error}.")

        # Se solicita ingresar la cantidad de unidades para el producto correspondiente
        cantidad_a_ingresar = ingresar_int_positivo("Cantidad: ", 0)

        # Se agrega la herramienta y la cantidad al inventario
        inventario.append({"herramienta": nombre_herramienta, "cantidad": cantidad_a_ingresar})

    print(f"\nSe ingresaron correctamente {cantidad_herramientas} herramientas nuevas al inventario.")
    input("\nPresione ENTER para continuar")


#######################################

# Visualizar inventario (Opción 2 del menú)
def visualizar_inventario():

    # Si el inventario está vacío se muestra un mensaje.
    if len(inventario) == 0:
        print("El inventario se encuentra vacío.")
        print("Debe realizar la carga inicial de herramientas desde la opción 1 del menú principal.")
        input("\nPresione ENTER para continuar")
        return

    print("\n--- VISUALIZAR INVENTARIO ---\n")

    # Se recorre la lista y muestra los nombres y cantidades.
    for herramienta in inventario:
        print(f"{herramienta["herramienta"].capitalize()} - {herramienta["cantidad"]} unidad/es.")
    
    input("\nPresione ENTER para continuar")


#######################################

# Consulta de stock (Opión 3 del menú)
def consultar_stock():

    # Si el inventario está vacío se muestra un mensaje.
    if len(inventario) == 0:
        print("El inventario se encuentra vacío.")
        print("Debe realizar la carga inicial de herramientas desde la opción 1 del menú principal.")
        input("\nPresione ENTER para continuar")
        return
    
    print("\n--- CONSULTA DE STOCK ---")

    # Nombre de la herramienta que se desea consultar
    nombre_herramienta = validar_nombre("\nNombre herramienta: ")

    # Valida si el producto ya se encuentra en el inventario.
    if validar_si_existe(nombre_herramienta):

        # En caso que exista, lo busca en el inventario
        for herramienta in inventario:
            
            # Muestra la cantidad de unidades del producto consultado
            if herramienta["herramienta"] == nombre_herramienta:
                print(f"\n Producto: {herramienta["herramienta"]} - Cantidad: {herramienta["cantidad"]} unidad/es ")
                input("\nPresione ENTER para continuar")
                return

    # Si la herramienta no está en el inventario se muetsra un mensaje y se vuelve al menú principal.
    else:
        print(f"\nLa herramienta -{nombre_herramienta}- no se encuentra en el catálogo.")
        input("\nPresine ENTER para continuar.")
        return


#######################################

# Informe de agotados (Opión 4 del menú)
def informe_agotados():

    # Si el inventario está vacío se muestra un mensaje.
    if len(inventario) == 0:
        print("El inventario se encuentra vacío.")
        print("Debe realizar la carga inicial de herramientas desde la opción 1 del menú principal.")
        input("\nPresione ENTER para continuar")
        return

    print("\n--- INFORME DE AGOTADOS ---\n")

    agotados = 0  # Contador para cantidad de productos agotados

    # Recorre la lista de inventario
    for herramienta in inventario:
        
        # Busca qué productos tienen el stock en 0.
        if herramienta["cantidad"] == 0:

            # Muestra el nombre de dicho producto.
            print(herramienta["herramienta"])
            agotados += 1  # Suma 1 al ocntador de productos agotados
    
    # Muestra un mensaje en caso de que haya productos sin stock
    if agotados > 0:
        print(f"\nHay {agotados} producto/s sin stock.")

    # Muestra mensaje en caso de que todos los productos cuenten con stock,
    else:
        print("Todos los productos cuentan con stock.")

    input("\nPresione ENTER para continuar")
    return


#######################################

# Alta de nuevo producto (Opión 5 del menú)
def alta_producto():

    # Si el inventario está vacío se muestra un mensaje.
    if len(inventario) == 0:
        print("El inventario se encuentra vacío.")
        print("Debe realizar la carga inicial de herramientas desde la opción 1 del menú principal.")
        input("\nPresione ENTER para continuar")
        return

    print("\n--- ALTA DE NUEVO PRODUCTO ---")

    #Se solicita el nombre de la herramienta a ingresar al inventario
    try:
        nombre_herramienta = input("\nNombre herramienta: ").strip().lower()

        # En caso de ingreso vacío
        if nombre_herramienta == "":
            raise ValueError("El nombre de la herramienta no puede estar vacío.")
        
        # Recorre el inventario para compobar si ya existe
        for elemento in inventario:     

            # Si ya existe guarda el tipo de error
            if elemento["herramienta"] == nombre_herramienta:
                raise ValueError(f"La herramienta -{nombre_herramienta}- ya se encuentra en el catálogo.")
        
        # Se pide la cantidad a ingresar
        cantidad_a_ingresar = input("Cantidad: ").strip()

        # Si la cantidad es un número float o contiene letras se guarda el tipo de error
        if not cantidad_a_ingresar.isdigit():
            raise ValueError(f"Debe ingresar un número entero mayor o igual que 0")

        # Si el número ingresado es menor a 0, se guarda el tipo de error
        if int(cantidad_a_ingresar) < 0:
            raise ValueError(f"Debe ingresar una cantidad mayor o igual que 0.")
    
    # Se muestra el error en caso de que exista
    except ValueError as error:
        print(f"ERROR: {error}")
        input("\nPresione ENTER para continuar")
        return

    # Si los valores ingresados son correctos, se agrega la herramienta nueva y la cantidad al inventario
    cantidad_a_ingresar = int(cantidad_a_ingresar)
    inventario.append({"herramienta": nombre_herramienta, "cantidad": cantidad_a_ingresar})
    input("\nPresione ENTER para continuar")
    return


#######################################

# Actualización de stock (Venta/Ingreso) (Opión 6 del menú)
def actualizar_stock():

    # Si el inventario está vacío se muestra un mensaje.
    if len(inventario) == 0:
        print("El inventario se encuentra vacío.")
        print("Debe realizar la carga inicial de herramientas desde la opción 1 del menú principal.")
        input("\nPresione ENTER para continuar")
        return

    print("\n--- ACTUALIZACIÓN DE STOCK ---")

    # Muestra un sub menú para las diferentes opciones
    while True:
        print("\n1. Venta")
        print("2. Ingreso")
        print("3. Volver al menú principal\n")

        # Bloque para ingresar la opción y comprobar validación
        while True:

            try:
                # Se ingresa la opción
                opcion =int(input("Opción: "))
                
                # Si se desea vender o ingresar productos de invoca a la función correspondiente.
                if opcion == 1 or opcion == 2:
                    venta_o_ingreso(opcion)
                    break
                
                # Si se eliga la ocpión de volver al menú se sale de la función
                elif opcion == 3:
                    return

                # Muestra error en caso de ingresar número fuera de rango.
                else:
                    print(f"\nERROR. Debe ingresar una opción válida (1-3).")

            # Muestra error en caso de ingreso inválido
            except ValueError:
                print(f"\nERROR: Debe ingresar un número válido (1-3).")


#######################################

# Venta o ingreso de mercadería - Función relacionada a la ocpión 6
def venta_o_ingreso(opcion):

    # Muestra un mensaje de acuerdo a la opción seleccionada.
    if opcion == 1:
        print("\n-- VENTA DE MERCADERÍA --")
    else:
        print("\n-- COMPRA DE MERCADERÍA --")

    while True:

        try:

            # Se pide el nombre de la herramienta
            nombre_herramienta = validar_nombre("\nNombre herramienta: ")

            # Valida que el producto se encuentre en el inventario
            if not validar_si_existe(nombre_herramienta):
                raise ValueError(f"La herramienta -{nombre_herramienta}- no se encuentra en el catálogo.")
            
            # Si el producto existe recorre el inventario
            for elemento in inventario:     

            # De haber coincidencia devuelve True, de lo contrario devuelve False
                if elemento["herramienta"] == nombre_herramienta:

                    # Si se seleccionó la opción VENTA, entra a este bloque.
                    if opcion == 1:

                        # Si el producto no tiene stock se guarda el tipo de error con raise
                        if elemento["cantidad"] == 0:
                            raise ValueError("La herramienta seleccionada se encuentra sin stock.")

                        # Si hay stock, entra a este bloque
                        else:
                            print(f"\nStock actual: {elemento["cantidad"]} unidad/es")

                            # Se pide cantidad que desea vender.
                            cantidad_a_vender = ingresar_int_positivo("Cantidad: ",1)

                            # Si hay stock suficiente se realiza la operación.
                            if cantidad_a_vender <= elemento["cantidad"]:

                                # Resta la unidades vendidas al stock
                                elemento["cantidad"] -= cantidad_a_vender  

                                print("\nOperación exitosa")
                                print(f"Se restaron {cantidad_a_vender} unidades al stock de {elemento["herramienta"]}.")
                                print(f"Stock actual: {elemento["cantidad"]}")
                                input("\nPresione ENTER para continuar")

                                return
                        
                            # Si no hay stock suficiente se guarda el error
                            else:
                                raise ValueError("Stock insuficiente. No se puede realizar la operacón.")
                        
                    # Si se seleccionó la opción INGRESO se entra a este bloque
                    else:

                        # Se pide la cantidad a comprar
                        cantidad_a_comprar = ingresar_int_positivo("Cantidad: ",1)

                        # Se ejecuta la operación
                        elemento["cantidad"] += cantidad_a_comprar

                        print("\nOperación exitosa")
                        print(f"Se ingresaron {cantidad_a_comprar} unidades al stock de {elemento["herramienta"]}.")
                        print(f"Stock actual: {elemento["cantidad"]}")
                        input("\nPresione ENTER para continuar")

                        return

        # En caso de surgir algun error lo muestra
        except ValueError as error:
            print(f"ERROR: {error}")

            # Pregunta al usuario si quiere reintentar sin tener que volver al menú anterior.
            while True:
                reintentar = input("\n¿Reintentar? (S/N)").strip().lower()

                if reintentar == "s":
                    break
                if reintentar == "n":
                    return
                else:
                    print("\nERROR: Debe seleccionar una opción válida.")



#####################################################################################################################
# Declaración de FUNCIONES SECUNDARIAS
#####################################################################################################################

# Ingresar y validar número entero positivo
# La función tiene 2 parámetros. El primero es el mensaje que se mostrará y el segundo el valor mínimo a ingresar.
def ingresar_int_positivo(mensaje, min):
    while True:
        try:
            # Si pide ingresar el número
            numero = int(input(mensaje))

            # Valida que el número ingresado sea mayor al mínimo
            if numero < min:
                print(f"ERROR: Debe ingresar un número entero mayor o igual que {min}.")
                continue
            
            return numero
        
        # Si hubiera un error en el ingreso se muestra un mensaje.
        except ValueError:
            print(f"ERROR: Debe ingresar un número entero mayor o igual que {min}.")


#######################################

# Comprueba si el nombre de la herramienta no sea un string vacío
def validar_nombre(mensaje):

    while True:

        try:
            # Se pide ingresar el nombre del producto
            herramienta = input(mensaje).strip().lower()
            
            # En caso de ingreso vacío se guarda el error
            if herramienta == "":
                raise ValueError("El nombre de la herramienta no puede estar vacío.")

            return herramienta
        
        # Se muestra el error en caso de producirse
        except ValueError as error:
            print(f"ERROR: {error}")


#######################################

# Comprueba si la herramienta existe o no en el inventario
def validar_si_existe(herramienta):

    # Recorre el inventario
    for elemento in inventario:     

        # De haber coincidencia devuelve True, de lo contrario devuelve False
        if elemento["herramienta"] == herramienta:
            return True
        
    return False


#############################################################################################################################
# EJECUCIÓN DEL PROGRAMA
#############################################################################################################################

# Se declara la lista vacía de inventario
inventario = []

# Ejecución del porgrama principal
programa_principal()
