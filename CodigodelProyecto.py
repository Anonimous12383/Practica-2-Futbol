from rich.console import Console
from rich.panel import Panel
from rich.table import Table
import random

console = Console()

def mostrar_menu():
    console.print(Panel("[bold green] MENÚ DE FÚTBOL INTERACTIVO [/bold green]"))
    console.print("1️.Ver equipos")
    console.print("2️.Simular partido")
    console.print("3️.Salir")

def mostrar_equipos():
    table = Table(title="Equipos Disponibles")

    table.add_column("Equipo", style="cyan")
    table.add_column("País", style="magenta")

    table.add_row("Real Madrid", "España")
    table.add_row("Barcelona", "España")
    table.add_row("Manchester City", "Inglaterra")
    table.add_row("Bayern Múnich", "Alemania")

    console.print(table)

def simular_partido():
    equipos = ["Real Madrid", "Barcelona", "Manchester City", "Bayern Múnich"]
    equipo1, equipo2 = random.sample(equipos, 2)

    goles1 = random.randint(0, 5)
    goles2 = random.randint(0, 5)

    resultado = f"{equipo1} {goles1} - {goles2} {equipo2}"
    console.print(Panel(resultado, title="Resultado del Partido", style="bold yellow"))

def main():
    while True:
        mostrar_menu()
        opcion = console.input("\n Elige una opción: ")

        if opcion == "1":
            mostrar_equipos()
        elif opcion == "2":
            simular_partido()
        elif opcion == "3":
            console.print("\n¡Gracias por usar el programa!", style="bold red")
            break
        else:
            console.print("Opción inválida", style="bold red")

if __name__ == "__main__":
    main()