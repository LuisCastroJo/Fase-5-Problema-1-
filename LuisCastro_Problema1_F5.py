# Nombre del estudiante: Luis Fernando Castro Joaqui
# Grupo: 213022_769
# Programa: Ingeniería Electrónica
# Código Fuente: autoría propia

# Columna 0: ID Cliente
# Columna 1: Duración (segundos)
# Columna 2: Eventos Clics
on = 's'
Datos= [        
 [101, 120, 5],
 [102, 185, 9],
 [103, 30,  1],
 [104, 240, 2],
 [105, 150, 2]
]

#Inicio del programa 
while on == 'S' or on == 's':
    
    def nivel_compromiso(duracion, clics):
        if duracion > 180 and clics > 8:
            return "Alto"
        elif duracion < 60 or clics < 3:
            return "Bajo"
        else:
            return "Medio"
        
    print("===== Resultados =====\n")
    for i in Datos:
        cliente_id = i[0]
        duracion = i[1]
        clics = i[2]
        compromiso = nivel_compromiso(duracion, clics)
        print(f"Cliente ID: {cliente_id}  Nivel de Compromiso: {compromiso}")

    on = input('Diligenciar de nuevo S/N: ')
    while on not in ('S', 's', 'N', 'n'):
        print('Incorrecto. Digite S o N.')
        on = input()

print('Gracias vuelva pronto\n')