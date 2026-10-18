firewall=80.55
antivirus=60
modulo=25.25
tecnico=300
print("===SISTEMA DE COTIZACIÓN Y DESPLIEGUE DE CIBERSEGURIDAD===")
usuarios=int(input("ingrese el numero de usuarios: "))
if usuarios >=1 and usuarios<=10:
    num_tecnicos=1
elif usuarios >=11 and usuarios<=50:
    num_tecnicos=3
elif usuarios >=51 and usuarios<=200:
    num_tecnicos=8
else:
    num_tecnicos=15
softwareindividual=firewall+antivirus+modulo
softwareglobal=(firewall+antivirus+modulo)*usuarios
mano_de_obra=num_tecnicos*tecnico
total=((firewall+antivirus+modulo)*usuarios)+(num_tecnicos*tecnico)
igv=(((firewall+antivirus+modulo)*usuarios)+(num_tecnicos*tecnico))*0.18
final=(((firewall+antivirus+modulo)*usuarios)+(num_tecnicos*tecnico))*1.18
print(60*"=")
print("              REPORTE FINAL DE COTIZACIÓN")
print(60*"=")
print(f"Total de usuarios evaluados:    {usuarios}")
print(f"Costo de software por usuario:    S/{softwareindividual}")
print(f"Subtotal software global:    S/{softwareglobal}")
print(f"Técnicos de despliegue requeridos:    {num_tecnicos}")
print(f"Costo total de mano de obra:    S/{mano_de_obra}")
print(40*"-")
print(f"Costo Neto Preliminar:    S/{total}")
print(f"IGV Aplicado(18%):    {igv}")
print(60*"=")
print(f"= COSTO FINAL DEL PROYECTO:    S/{final}")
print(60*"=")
    