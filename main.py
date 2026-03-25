import analyzer 
from rich.console import Console
from rich.table import Table
from rich.panel import Panel

def main():
    console = Console()
    console.print(Panel("[bold cyan]Bienvenido a el analizador de errores[/]", title="PySecAnalyzer")) 
    while True:
        console.print("Ingresa la ruta del proyecto a analizar: (si quiere salir escriba 'exit')")
        input_path = console.input()
        if input_path == "exit":
            exit()
        hallazgos = analyzer.analizar_proyecto(rf"{input_path}")
        reporte(hallazgos)

def reporte(hallazgos):
    console = Console()
    hallazgos_criticos : int = 0
    hallazgos_medios : int = 0
    hallazgos_informativos : int = 0
    Nivel_de_severidad : int = 0
    if hallazgos:
        tabla = Table(show_header=True, expand=True)
        tabla.add_column("Archivo", style="dim") 
        tabla.add_column("Linea", justify="center")
        tabla.add_column("Vulnerabilidad")
        tabla.add_column("Sugererencia", style="green")
        for h in hallazgos:
            if str(h['severidad']) == "Alto":
                Nivel_de_severidad += 3
                hallazgos_criticos += 1
                error_display = f"[bold red]{h['error']}[/]"
            elif str(h['severidad']) == "Medio":
                Nivel_de_severidad += 2
                hallazgos_medios += 1
                error_display = f"[yellow]{h['error']}[/]"
            else:
                hallazgos_informativos += 1
                Nivel_de_severidad += 1
                error_display = f"[blue]{h['error']}[/]"
            tabla.add_row(
                (h['archivo']),
                str(h['linea']),
                error_display,
                h['fix'],
                end_section = True             
            )
        console.print(tabla)
        console.print(f"[bold red]Hallazgos críticos: {hallazgos_criticos} [/]")
        console.print(f"[bold yellow]Hallazgos medios: {hallazgos_medios} [/]")
        console.print(f"[bold blue]Hallazgos informativos: {hallazgos_informativos} [/]")
        console.print(f"[bold magenta]Nivel de severidad acumulado: {Nivel_de_severidad} [/]")
    else:
        console.print("No se encontraron amenazas")

if __name__ == "__main__":
    main()