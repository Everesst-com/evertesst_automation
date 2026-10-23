import pathlib

def combineer_yaml_bestanden(bron_folder: str, output_bestand: str):
    """
    Leest alle .yaml bestanden recursief uit bron_folder en schrijft ze naar output_bestand.
    """
    bron_pad = pathlib.Path(bron_folder)
    # Controleer of de bron map daadwerkelijk bestaat
    if not bron_pad.exists() or not bron_pad.is_dir():
        print(f"Fout: De map '{bron_folder}' is niet gevonden.")
        return

    # Open het Markdown bestand in write-modus ('w') met UTF-8 encoding
    with open(output_bestand, 'w', encoding='utf-8') as out_file:
        # rglob('*.yaml') zoekt recursief naar alle .yaml bestanden in de folder en kind-folders
        yaml_bestanden = list(bron_pad.rglob('*.yaml'))
        if not yaml_bestanden:
            print(f"Geen .yaml bestanden gevonden in '{bron_folder}'.")
            return

        for yaml_pad in yaml_bestanden:
            # Open en lees het huidige .yaml bestand
            with open(yaml_pad, 'r', encoding='utf-8') as in_file:
                inhoud = in_file.read()

            # Schrijf de gevraagde header (met de naam van het bestand)
            out_file.write(f"# FILE {yaml_pad.name}\n")

            # Schrijf de inhoud van het .yaml bestand
            out_file.write(inhoud)

            # Zorg ervoor dat het bestand altijd eindigt met een newline voor de leesbaarheid,
            # mocht het originele yaml bestand dat niet doen.
            if not inhoud.endswith('\n'):
                out_file.write('\n')

            # Extra witregel tussen bestanden voor een nette Markdown opmaak
            out_file.write('\n')

    print(f"Succes! {len(yaml_bestanden)} bestanden zijn samengevoegd in '{output_bestand}'.")

# Uitvoering van het script
if __name__ == "__main__":
    input_folder = "pulsar_yaml_files"
    output_md = "public_events_contracts.md"

    combineer_yaml_bestanden(input_folder, output_md)
