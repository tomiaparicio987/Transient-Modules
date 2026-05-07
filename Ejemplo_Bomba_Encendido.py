# -*- coding: utf-8 -*-
"""
Created on Thu Apr 16 17:17:05 2026

@author: Usuario
"""

import math
import TM_V1_06052026 as tm
import importlib 
importlib.reload(tm)
import matplotlib.pyplot as plt

# 1. Cargar datos del archivo
data = tm.Input('Input_BombaEncendido.txt')



output_file = 'output_BombaEncendido_aparicio.txt'



# 2. Definir componentes

pipe          = tm.Pipe(data.pipe_data)
output        = tm.Output(data.output_data)
device_inline = tm.DeviceInline(data.device_data, pipe)

# 3. Definir condiciones de contorno

ubc = tm.UpstreamBoundaryCondition(data.ubc_data)
dbc = tm.DownstreamBoundaryCondition(pipe, data.dbc_data)

# 4. Crear la Malla

device = device_inline.device
mesh   = tm.Mesh(pipe, ubc, dbc, output.nbr_of_els, state=1, device=device)

# 5. Calcular Estado Estacionario

mesh.steady_state()

#Steady state
time = 0
mesh.steady_state()
mesh.output_printer(output_file, 'w')

#Unsteady state
while time < output.simulation_time:
    print(f'Time is {time:.2f} s')
    time += mesh.delta_time
    mesh.extrapolate(time)
    mesh.output_printer(output_file, 'a')
    
print("Generando video de la animacion...")
tm.Viz(
    filename   = output_file,
    videofile  = 'Simulacion_BombaEncendido_aparicio.avi',
    x_max      = pipe.length,
    delta_time = mesh.delta_time,
    xlabel     = 'Lenght (m)',
    ylabel     = 'Head (m)',
    y2label    = 'Discharge (m3/s)',
    dpi_value  = 100,
)
print("Video guardado como 'Simulacion_BombaEncendido_aparicio.avi'")
plt.show()