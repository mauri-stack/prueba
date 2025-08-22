import pyvisa as visa


#Conectar instrumento a la computadora mediante un puerto (USB, GPIB, Serial, LAN)

# Abro el resource manager
rm = visa.ResourceManager()
# Me fijo qué instrumentos tengo conectados
rm.list_resources()




#Guardamos el id del instrumento en una variable
resource_name_instrumento='USB::0x0699::0x0368::C033542::INSTR'

#Inicializamos el instrumento (lo renomramos para que sea más corto acceder a él)
instrumento = rm.open_resource(resource_name_instrumento)



#Está bueno para checkear que pueimos bien el id pedirle a los instrumentos que se identifiquen

print(osci.query('*IDN?'))



#Para mandale querys y writes al instrumento, escibimos:

#instrumento.query('Comando y argumentos en SCPI ') o instrumento.write('Comando y argumentos en SCPI ')

#Los comandos de cada instumento en SCPI se encuentran en sus manuales de programación. Muchos comandos hacen lo mismo en diferentes
#instrumentos pero pasa que un mismo comando hace cosas diferentes para distintos instrumentos así que siempre checkear.
#(se pueden usar "" o '', es lo mismo, pero no mezclarlas en una misma línea "' (creo))





#En general, en los manuales de programación de los instrumentos, describen los comandos usando la notación de Backus-Naur Form (notación BNF):
#
#       símbolo       significado
#         < >             elemento definido, una variable(creo)
#       ::= o :=          se define como
#          |              o exclusivo (exclusive OR)
#         { }             grupo; un elemento es requerido (podés poner una de esas opciones)
#         [ ]             opcional, puede ser omitido
#         ...             los elementos previos pueden repetirse
#         ( )             comentario


