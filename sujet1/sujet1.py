"""
Sujet 1 : Gestion des projets étudiants
Application permettant de gérer les projets des étudiants pour l'année scolaire courante.
"""

from datetime import date
from typing import Optional


class Formation:
    """Représente une formation universitaire."""

    def __init__(self, id_formation: int, nom: str, promotion: str):
        self.__id_formation = id_formation
        self.__nom = nom
        self.__promotion = promotion

    @property
    def id_formation(self) -> int:
        return self.__id_formation

    @property
    def nom(self) -> str:
        return self.__nom

    @nom.setter
    def nom(self, valeur: str):
        if not valeur.strip():
            raise ValueError("Le nom de la formation ne peut pas être vide.")
        self.__nom = valeur

    @property
    def promotion(self) -> str:
        return self.__promotion

    @promotion.setter
    def promotion(self, valeur: str):
        valeurs_valides = {"Initiale", "En Alternance", "Formation Continue"}
        if valeur not in valeurs_valides:
            raise ValueError(f"Promotion invalide. Valeurs acceptées : {valeurs_valides}")
        self.__promotion = valeur

    def __str__(self) -> str:
        return f"Formation({self.__nom} - {self.__promotion})"

    def __repr__(self) -> str:
        return f"Formation(id={self.__id_formation}, nom='{self.__nom}', promotion='{self.__promotion}')"


class Etudiant:
    """Représente un étudiant identifié par un numéro unique."""

    def __init__(self, id_etudiant: int, nom: str, prenom: str, formation: Formation):
        self.__id_etudiant = id_etudiant
        self.__nom = nom
        self.__prenom = prenom
        self.__formation = formation

    @property
    def id_etudiant(self) -> int:
        return self.__id_etudiant

    @property
    def nom(self) -> str:
        return self.__nom

    @property
    def prenom(self) -> str:
        return self.__prenom

    @property
    def formation(self) -> Formation:
        return self.__formation

    @formation.setter
    def formation(self, f: Formation):
        self.__formation = f

    def __str__(self) -> str:
        return f"Etudiant({self.__prenom} {self.__nom})"

    def __repr__(self) -> str:
        return (f"Etudiant(id={self.__id_etudiant}, nom='{self.__nom}', "
                f"prenom='{self.__prenom}', formation={self.__formation!r})")


class Projet:
    """Représente un projet académique identifié par un numéro unique."""

    def __init__(self, id_projet: int, matiere: str, sujet: str, date_remise_prevue: date):
        self.__id_projet = id_projet
        self.__matiere = matiere
        self.__sujet = sujet
        self.__date_remise_prevue = date_remise_prevue

    @property
    def id_projet(self) -> int:
        return self.__id_projet

    @property
    def matiere(self) -> str:
        return self.__matiere

    @property
    def sujet(self) -> str:
        return self.__sujet

    @property
    def date_remise_prevue(self) -> date:
        return self.__date_remise_prevue

    def __str__(self) -> str:
        return f"Projet({self.__matiere} - '{self.__sujet}')"

    def __repr__(self) -> str:
        return (f"Projet(id={self.__id_projet}, matiere='{self.__matiere}', "
                f"sujet='{self.__sujet}', date_prevue={self.__date_remise_prevue})")


class Binome:
    """
    Représente un binôme d'étudiants pour un projet donné.
    Identifié par un numéro relatif au projet.
    """

    PENALITE_PAR_JOUR = 0.5  # points déduits par jour de retard

    def __init__(self, id_relatif: int, projet: Projet,
                 etudiant1: Etudiant, etudiant2: Optional[Etudiant] = None):
        self.__id_relatif = id_relatif
        self.__projet = projet
        self.__etudiant1 = etudiant1
        self.__etudiant2 = etudiant2
        self.__date_remise_effective: Optional[date] = None
        self.__note_rapport: Optional[float] = None
        self.__note_soutenance1: Optional[float] = None
        self.__note_soutenance2: Optional[float] = None

    @property
    def id_relatif(self) -> int:
        return self.__id_relatif

    @property
    def projet(self) -> Projet:
        return self.__projet

    @property
    def etudiant1(self) -> Etudiant:
        return self.__etudiant1

    @property
    def etudiant2(self) -> Optional[Etudiant]:
        return self.__etudiant2

    @property
    def date_remise_effective(self) -> Optional[date]:
        return self.__date_remise_effective

    @date_remise_effective.setter
    def date_remise_effective(self, d: date):
        self.__date_remise_effective = d

    @property
    def note_rapport(self) -> Optional[float]:
        return self.__note_rapport

    @note_rapport.setter
    def note_rapport(self, note: float):
        if not 0 <= note <= 20:
            raise ValueError("La note de rapport doit être entre 0 et 20.")
        self.__note_rapport = note

    @property
    def note_soutenance1(self) -> Optional[float]:
        return self.__note_soutenance1

    @note_soutenance1.setter
    def note_soutenance1(self, note: float):
        if not 0 <= note <= 20:
            raise ValueError("La note de soutenance doit être entre 0 et 20.")
        self.__note_soutenance1 = note

    @property
    def note_soutenance2(self) -> Optional[float]:
        return self.__note_soutenance2

    @note_soutenance2.setter
    def note_soutenance2(self, note: float):
        if not 0 <= note <= 20:
            raise ValueError("La note de soutenance doit être entre 0 et 20.")
        self.__note_soutenance2 = note

    def _calculer_penalite(self) -> float:
        """Calcule la pénalité de retard en points."""
        if self.__date_remise_effective is None:
            return 0.0
        delta = (self.__date_remise_effective - self.__projet.date_remise_prevue).days
        jours_retard = max(0, delta)
        return jours_retard * self.PENALITE_PAR_JOUR

    def calculer_note_finale(self, etudiant: Etudiant) -> Optional[float]:
        """
        Calcule la note finale (non stockée) pour un étudiant du binôme.
        Note finale = moyenne(rapport, soutenance) - pénalité
        """
        if self.__note_rapport is None:
            return None

        if etudiant == self.__etudiant1:
            soutenance = self.__note_soutenance1
        elif etudiant == self.__etudiant2:
            soutenance = self.__note_soutenance2
        else:
            raise ValueError("Cet étudiant n'appartient pas à ce binôme.")

        if soutenance is None:
            return None

        moyenne = (self.__note_rapport + soutenance) / 2
        note_finale = max(0.0, moyenne - self._calculer_penalite())
        return round(note_finale, 2)

    def __str__(self) -> str:
        membres = str(self.__etudiant1)
        if self.__etudiant2:
            membres += f" & {self.__etudiant2}"
        return f"Binome #{self.__id_relatif} [{membres}] - {self.__projet}"

    def __repr__(self) -> str:
        return (f"Binome(id_relatif={self.__id_relatif}, projet={self.__projet!r}, "
                f"etudiant1={self.__etudiant1!r})")


class GestionProjets:
    """Classe principale pour gérer l'ensemble des projets, formations et étudiants."""

    def __init__(self):
        self.__formations: list[Formation] = []
        self.__etudiants: list[Etudiant] = []
        self.__projets: list[Projet] = []
        self.__binomes: list[Binome] = []

    def ajouter_formation(self, formation: Formation):
        self.__formations.append(formation)

    def ajouter_etudiant(self, etudiant: Etudiant):
        self.__etudiants.append(etudiant)

    def ajouter_projet(self, projet: Projet):
        self.__projets.append(projet)

    def ajouter_binome(self, binome: Binome):
        self.__binomes.append(binome)

    def lister_etudiants_par_formation(self, formation: Formation) -> list[Etudiant]:
        return [e for e in self.__etudiants if e.formation == formation]

    def lister_binomes_par_projet(self, projet: Projet) -> list[Binome]:
        return [b for b in self.__binomes if b.projet == projet]

    def afficher_notes_projet(self, projet: Projet):
        print(f"\n=== Notes pour {projet} ===")
        for binome in self.lister_binomes_par_projet(projet):
            print(f"\n  {binome}")
            for etudiant in [binome.etudiant1, binome.etudiant2]:
                if etudiant:
                    note = binome.calculer_note_finale(etudiant)
                    note_str = f"{note}/20" if note is not None else "non disponible"
                    print(f"    {etudiant} -> Note finale : {note_str}")

    def __str__(self) -> str:
        return (f"GestionProjets({len(self.__formations)} formations, "
                f"{len(self.__etudiants)} étudiants, {len(self.__projets)} projets)")


if __name__ == '__main__':
    # --- Création des formations ---
    f1 = Formation(1, "MIAGE-IF", "Initiale")
    f2 = Formation(2, "MIAGE-SITN", "En Alternance")

    # --- Création des étudiants ---
    e1 = Etudiant(101, "Dupont", "Alice", f1)
    e2 = Etudiant(102, "Martin", "Bob", f1)
    e3 = Etudiant(103, "Lemaire", "Clara", f2)
    e4 = Etudiant(104, "Bernard", "David", f2)

    # --- Création des projets ---
    p1 = Projet(1, "Entrepôt de données", "Conception d'un DWH", date(2025, 3, 15))
    p2 = Projet(2, "J2EE", "Application web Java EE", date(2025, 4, 1))

    # --- Création des binômes ---
    b1 = Binome(1, p1, e1, e2)
    b2 = Binome(2, p1, e3, e4)
    b1_j2ee = Binome(1, p2, e1, e3)

    # --- Saisie des dates de remise effectives ---
    b1.date_remise_effective = date(2025, 3, 17)   # 2 jours de retard
    b2.date_remise_effective = date(2025, 3, 15)   # à temps
    b1_j2ee.date_remise_effective = date(2025, 4, 1)  # à temps

    # --- Saisie des notes ---
    b1.note_rapport = 14.0
    b1.note_soutenance1 = 16.0
    b1.note_soutenance2 = 13.0

    b2.note_rapport = 17.0
    b2.note_soutenance1 = 15.0
    b2.note_soutenance2 = 18.0

    b1_j2ee.note_rapport = 12.0
    b1_j2ee.note_soutenance1 = 14.0
    b1_j2ee.note_soutenance2 = 11.0

    # --- Gestion globale ---
    gestion = GestionProjets()
    for obj in [f1, f2]:
        gestion.ajouter_formation(obj)
    for obj in [e1, e2, e3, e4]:
        gestion.ajouter_etudiant(obj)
    for obj in [p1, p2]:
        gestion.ajouter_projet(obj)
    for obj in [b1, b2, b1_j2ee]:
        gestion.ajouter_binome(obj)

    # --- Affichage des résultats ---
    print(gestion)
    gestion.afficher_notes_projet(p1)
    gestion.afficher_notes_projet(p2)

    print("\n--- Étudiants MIAGE-IF ---")
    for e in gestion.lister_etudiants_par_formation(f1):
        print(f"  {e} ({e.formation})")
