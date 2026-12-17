from pathlib import Path    
import sys
import shutil
import argparse

parse = argparse.ArgumentParser(description="La copie de tout fichiers et sous-fichiers Python" )

parse.add_argument("-c" , "--chemin" , help="Le chemin vers le dossier cible" , required=True)

#parse.add_argument("-n" , "--niveau" , help="Le niveau de couches pour la recherche des fichiers")

parse.add_argument("-f" , "--format" , metavar="format" , help="L'extension des fichiers à copier (.py par defaut)" , default=".py" , type = str)

chemin_initial = parse.parse_args().chemin

format_recherche = parse.parse_args().format

def main(chemin_initial: str ) -> str|None:

    chemin_converti = Path(chemin_initial).expanduser()

    if not chemin_converti.exists():

        print("Le dossier ou fichier n'existe pas !")

        return None

    if not chemin_converti.is_dir():

        print("Ceci n'est pas un dossier")

        return None

    fichiers_python = []
    
    for i in chemin_converti.rglob("*"):

        if i.is_file() and i.suffix.lower() == format_recherche:
            
            fichiers_python.append(i)

    if not fichiers_python:

            print(f"Pas de fichier du type '{format_recherche}' dans ce dossier !")

            return None

    if "win" in sys.platform.lower() :

        nouveau_dossier_python = Path("~/Desktop").expanduser() / "FicHieRs_PyThOn"

    if "linux" in sys.platform.lower() : 

        nouveau_dossier_python = Path("~/Bureau").expanduser() / "FicHieRs_PyThOn"

    nouveau_dossier_python.mkdir(exist_ok=True , parents=True)

    nombre_fichiers = 0

    for fichiers in fichiers_python: 

        destination_fichier = nouveau_dossier_python / fichiers.name

        if destination_fichier == nouveau_dossier_python / Path(__file__).name :

            continue

        try:

            shutil.copy2(fichiers,destination_fichier)

            nombre_fichiers += 1 

        except (PermissionError , OSError ):

            continue

        except KeyboardInterrupt:

            return None

    print( f'Dossier {nouveau_dossier_python.stem} crée sur le Bureau et copie de {nombre_fichiers} fichiers avec succés !')

if __name__ ==  "__main__" :

    main(chemin_initial)

