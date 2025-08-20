import json
from urllib.request import urlopen

server = "http://aflowlib.duke.edu/AFLOWDATA/LIB2_RAW/"

material = input("Digite o material (ex: AgTi): ")

try:
   
    entries_url = f"{server}?aflowlib_entries"
    entries = urlopen(entries_url).read().decode("utf-8").split(",")

    material_entries = [e for e in entries if material in e]

    if not material_entries:
        print(f"Material {material} não encontrado no AFLOW.")
    else:
        print("\nResultados encontrados:")
        for i, entry in enumerate(material_entries, start=1):
            print(f"{i}. {entry}")

        choice = int(input("\nDigite o número do material desejado: ")) - 1
        chosen_entry = material_entries[choice]

        # Exibe o primeiro item da entrada: aflowlib_entries
        url = f"{server}{chosen_entry}/1"

        data = json.loads(urlopen(url + "?format=json").read().decode("utf-8"))

        print("\n=== Dados do Material ===")
        print("Composto:", data.get("compound", "não disponível"))
        print("Densidade:", data.get("density", "não disponível"), "g/cm3")
        print("Gap de energia:", data.get("Egap", "não disponível"), "eV")
        print("Número de átomos:", data.get("natoms", "não disponível"))

except Exception as e:
    print("Erro ao buscar dados.")
    print("Detalhes:", e)