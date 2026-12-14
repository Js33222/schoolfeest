def toon_menu() -> None:
    print("\n=== SCHOOLFEEST MANAGER ===")
    print("1. Registreer aanmeldingen")
    print("2. Bekijk aanmeldingen")
    print("3. Voeg nummer toe aan playlist")
    print("4. Bekijk playlist")
    print("5. Verwerk betaling")
    print("6. Verwerk aanwezigheid")
    print("7. Bekijk status")
    print("8. Einde programma")


def registreer_aanmeldingen(aanmeldingen: set[str], statussen: dict[str, tuple[bool, bool]]) -> None:
    invoer = input("Geef komma-gescheiden namen op: ")
    namen = [naam.strip() for naam in invoer.split(",") if naam.strip()]

    for naam in namen:
        if naam in aanmeldingen:
            print(f"{naam} is al aangemeld.")
        else:
            aanmeldingen.add(naam)
            statussen[naam] = (False, False)
            print(f"{naam} is aangemeld.")


def bekijk_aanmeldingen(aanmeldingen: set[str]) -> None:
    print("\n--- Aanmeldingen ---")
    if not aanmeldingen:
        print("Nog geen aanmeldingen.")
        return

    for naam in sorted(aanmeldingen):
        print(naam)


def voeg_nummer_toe(playlist: list[tuple[str, str]]) -> None:
    titel = input("Titel van het nummer: ").strip()
    artiest = input("Naam van de artiest: ").strip()

    if not titel or not artiest:
        print("Titel en artiest mogen niet leeg zijn.")
        return

    playlist.append((artiest, titel))
    print(f"Toegevoegd aan playlist: {artiest} - {titel}")


def bekijk_playlist(playlist: list[tuple[str, str]]) -> None:
    print("\n--- Playlist ---")
    if not playlist:
        print("De playlist is nog leeg.")
        return

    for index, (artiest, titel) in enumerate(playlist, start=1):
        print(f"{index}. {artiest} - {titel}")


def verwerk_betaling(aanmeldingen: set[str], statussen: dict[str, tuple[bool, bool]]) -> None:
    naam = input("Voor welke persoon is er betaald? ").strip()

    if naam not in aanmeldingen:
        print(f"{naam} staat niet op de aanmeldingenlijst.")
        return

    _, aanwezig = statussen.get(naam, (False, False))
    statussen[naam] = (True, aanwezig)
    print(f"Betaling verwerkt voor {naam}.")


def verwerk_aanwezigheid(aanmeldingen: set[str], statussen: dict[str, tuple[bool, bool]]) -> None:
    naam = input("Welke persoon is aangekomen op het feest? ").strip()

    if naam not in aanmeldingen:
        print(f"{naam} staat niet op de aanmeldingenlijst.")
        return

    betaald, _ = statussen.get(naam, (False, False))
    statussen[naam] = (betaald, True)
    print(f"Aanwezigheid verwerkt voor {naam}.")


def bekijk_status(aanmeldingen: set[str], statussen: dict[str, tuple[bool, bool]]) -> None:
    naam = input("Voor welke naam wil je de status zien? ").strip()

    if naam not in aanmeldingen:
        print(f"{naam} is niet aangemeld.")
        return

    betaald, aanwezig = statussen.get(naam, (False, False))
    print(f"\n--- Status voor {naam} ---")
    print("Aangemeld: Ja")
    print(f"Betaald: {'Ja' if betaald else 'Nee'}")
    print(f"Aanwezig: {'Ja' if aanwezig else 'Nee'}")


def main() -> None:
    aanmeldingen: set[str] = set()
    playlist: list[tuple[str, str]] = []
    statussen: dict[str, tuple[bool, bool]] = {}

    while True:
        toon_menu()
        keuze = input("Kies je optie: ").strip()

        match keuze:
            case "1":
                registreer_aanmeldingen(aanmeldingen, statussen)
            case "2":
                bekijk_aanmeldingen(aanmeldingen)
            case "3":
                voeg_nummer_toe(playlist)
            case "4":
                bekijk_playlist(playlist)
            case "5":
                verwerk_betaling(aanmeldingen, statussen)
            case "6":
                verwerk_aanwezigheid(aanmeldingen, statussen)
            case "7":
                bekijk_status(aanmeldingen, statussen)
            case "8":
                print("Einde programma")
                break
            case _:
                print("Ongeldige input")


if __name__ == "__main__":
    main()
