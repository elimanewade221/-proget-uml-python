"""
Sujet 2 : Auto-école — Gestion des examens théoriques du code de la route.
"""

from datetime import date, time
from typing import Optional


class Question:
    """Représente une question du code de la route."""

    def __init__(self, intitule: str, reponse: str, difficulte: int, theme: str):
        self.__intitule = intitule
        self.__reponse = reponse
        self.__difficulte = difficulte
        self.__theme = theme

    @property
    def intitule(self) -> str:
        return self.__intitule

    @property
    def reponse(self) -> str:
        return self.__reponse

    @property
    def difficulte(self) -> int:
        return self.__difficulte

    @property
    def theme(self) -> str:
        return self.__theme

    def __str__(self) -> str:
        return f"Question('{self.__intitule[:40]}...', thème={self.__theme})"

    def __repr__(self) -> str:
        return (f"Question(intitule='{self.__intitule}', difficulte={self.__difficulte}, "
                f"theme='{self.__theme}')")


class QuestionSerie:
    """Association entre une Question et une Série avec son numéro d'ordre."""

    def __init__(self, question: Question, numero_ordre: int):
        self.__question = question
        self.__numero_ordre = numero_ordre

    @property
    def question(self) -> Question:
        return self.__question

    @property
    def numero_ordre(self) -> int:
        return self.__numero_ordre

    def __repr__(self) -> str:
        return f"QuestionSerie(ordre={self.__numero_ordre}, question={self.__question!r})"


class Serie:
    """
    Représente une série de 40 questions appartenant à un CD-ROM.
    Numérotée de 1 à 6 par CD-ROM.
    """

    NB_QUESTIONS = 40

    def __init__(self, numero: int, cd_rom: 'CDROM'):
        if not 1 <= numero <= 6:
            raise ValueError("Le numéro de série doit être compris entre 1 et 6.")
        self.__numero = numero
        self.__cd_rom = cd_rom
        self.__questions_serie: list[QuestionSerie] = []

    @property
    def numero(self) -> int:
        return self.__numero

    @property
    def cd_rom(self) -> 'CDROM':
        return self.__cd_rom

    @property
    def questions(self) -> list[QuestionSerie]:
        return list(self.__questions_serie)

    def ajouter_question(self, question: Question, numero_ordre: int):
        if len(self.__questions_serie) >= self.NB_QUESTIONS:
            raise ValueError("Une série ne peut contenir que 40 questions.")
        self.__questions_serie.append(QuestionSerie(question, numero_ordre))

    def __str__(self) -> str:
        return f"Serie(n°{self.__numero} du {self.__cd_rom})"

    def __repr__(self) -> str:
        return f"Serie(numero={self.__numero}, cd_rom={self.__cd_rom!r})"


class CDROM:
    """Représente un CD-ROM contenant 6 séries de questions."""

    def __init__(self, id_cdrom: int, editeur: str):
        self.__id_cdrom = id_cdrom
        self.__editeur = editeur
        self.__series: list[Serie] = []

    @property
    def id_cdrom(self) -> int:
        return self.__id_cdrom

    @property
    def editeur(self) -> str:
        return self.__editeur

    @property
    def series(self) -> list[Serie]:
        return list(self.__series)

    def ajouter_serie(self, serie: Serie):
        if len(self.__series) >= 6:
            raise ValueError("Un CD-ROM ne peut contenir que 6 séries.")
        self.__series.append(serie)

    def get_serie(self, numero: int) -> Optional[Serie]:
        for s in self.__series:
            if s.numero == numero:
                return s
        return None

    def __str__(self) -> str:
        return f"CDROM(n°{self.__id_cdrom}, éditeur={self.__editeur})"

    def __repr__(self) -> str:
        return f"CDROM(id={self.__id_cdrom}, editeur='{self.__editeur}')"


class Eleve:
    """Représente un élève de l'auto-école."""

    def __init__(self, id_eleve: int, nom: str, prenom: str,
                 adresse: str, date_naissance: date):
        self.__id_eleve = id_eleve
        self.__nom = nom
        self.__prenom = prenom
        self.__adresse = adresse
        self.__date_naissance = date_naissance
        self.__participations: list['ParticipationSeance'] = []
        self.__examens: list['ResultatExamen'] = []

    @property
    def id_eleve(self) -> int:
        return self.__id_eleve

    @property
    def nom(self) -> str:
        return self.__nom

    @property
    def prenom(self) -> str:
        return self.__prenom

    @property
    def adresse(self) -> str:
        return self.__adresse

    @property
    def date_naissance(self) -> date:
        return self.__date_naissance

    def ajouter_participation(self, participation: 'ParticipationSeance'):
        self.__participations.append(participation)

    def ajouter_resultat_examen(self, resultat: 'ResultatExamen'):
        self.__examens.append(resultat)

    def peut_passer_examen(self) -> bool:
        """
        Retourne True si les 4 dernières séances ont toutes <= 5 fautes.
        """
        if len(self.__participations) < 4:
            return False
        quatre_dernieres = sorted(self.__participations,
                                  key=lambda p: p.seance.date_heure)[-4:]
        return all(p.nb_fautes <= 5 for p in quatre_dernieres)

    def a_echoue_examen(self) -> bool:
        """Retourne True si l'élève a échoué au moins une fois à l'examen."""
        return any(not r.recu for r in self.__examens)

    def __str__(self) -> str:
        return f"Eleve({self.__prenom} {self.__nom})"

    def __repr__(self) -> str:
        return (f"Eleve(id={self.__id_eleve}, nom='{self.__nom}', "
                f"prenom='{self.__prenom}', naissance={self.__date_naissance})")


class Seance:
    """Représente une séance de code avec une série de questions projetée."""

    def __init__(self, id_seance: int, date_seance: date, heure: time, serie: Serie):
        self.__id_seance = id_seance
        self.__date_seance = date_seance
        self.__heure = heure
        self.__serie = serie

    @property
    def id_seance(self) -> int:
        return self.__id_seance

    @property
    def date_heure(self):
        from datetime import datetime
        return datetime.combine(self.__date_seance, self.__heure)

    @property
    def date_seance(self) -> date:
        return self.__date_seance

    @property
    def heure(self) -> time:
        return self.__heure

    @property
    def serie(self) -> Serie:
        return self.__serie

    def __str__(self) -> str:
        return f"Seance({self.__date_seance} {self.__heure} — {self.__serie})"

    def __repr__(self) -> str:
        return f"Seance(id={self.__id_seance}, date={self.__date_seance}, serie={self.__serie!r})"


class ParticipationSeance:
    """Résultat d'un élève à une séance (nombre de fautes)."""

    def __init__(self, eleve: Eleve, seance: Seance, nb_fautes: int):
        if not 0 <= nb_fautes <= 40:
            raise ValueError("Le nombre de fautes doit être entre 0 et 40.")
        self.__eleve = eleve
        self.__seance = seance
        self.__nb_fautes = nb_fautes

    @property
    def eleve(self) -> Eleve:
        return self.__eleve

    @property
    def seance(self) -> Seance:
        return self.__seance

    @property
    def nb_fautes(self) -> int:
        return self.__nb_fautes

    def __str__(self) -> str:
        return f"{self.__eleve} — {self.__seance} : {self.__nb_fautes} faute(s)"

    def __repr__(self) -> str:
        return (f"ParticipationSeance(eleve={self.__eleve!r}, "
                f"seance={self.__seance!r}, nb_fautes={self.__nb_fautes})")


class Examen:
    """Représente une date d'examen théorique (max 8 élèves)."""

    MAX_ELEVES = 8

    def __init__(self, id_examen: int, date_examen: date):
        self.__id_examen = id_examen
        self.__date_examen = date_examen
        self.__resultats: list['ResultatExamen'] = []

    @property
    def id_examen(self) -> int:
        return self.__id_examen

    @property
    def date_examen(self) -> date:
        return self.__date_examen

    @property
    def resultats(self) -> list['ResultatExamen']:
        return list(self.__resultats)

    def inscrire_eleve(self, eleve: Eleve, nb_fautes: int) -> 'ResultatExamen':
        if len(self.__resultats) >= self.MAX_ELEVES:
            raise ValueError("Capacité maximale de l'examen atteinte (8 élèves).")
        if not eleve.peut_passer_examen():
            raise ValueError(f"{eleve} n'est pas autorisé(e) à passer l'examen.")
        resultat = ResultatExamen(eleve, self, nb_fautes)
        self.__resultats.append(resultat)
        eleve.ajouter_resultat_examen(resultat)
        return resultat

    def __str__(self) -> str:
        return f"Examen({self.__date_examen}, {len(self.__resultats)}/{self.MAX_ELEVES} élèves)"

    def __repr__(self) -> str:
        return f"Examen(id={self.__id_examen}, date={self.__date_examen})"


class ResultatExamen:
    """Résultat d'un élève à un examen théorique (seuil : <= 5 fautes pour réussir)."""

    SEUIL_REUSSITE = 5

    def __init__(self, eleve: Eleve, examen: Examen, nb_fautes: int):
        self.__eleve = eleve
        self.__examen = examen
        self.__nb_fautes = nb_fautes

    @property
    def eleve(self) -> Eleve:
        return self.__eleve

    @property
    def examen(self) -> Examen:
        return self.__examen

    @property
    def nb_fautes(self) -> int:
        return self.__nb_fautes

    @property
    def recu(self) -> bool:
        return self.__nb_fautes <= self.SEUIL_REUSSITE

    def __str__(self) -> str:
        statut = "RECU" if self.recu else "RECALE"
        return f"{self.__eleve} - Examen {self.__examen.date_examen} : {self.__nb_fautes} faute(s) -> {statut}"

    def __repr__(self) -> str:
        return (f"ResultatExamen(eleve={self.__eleve!r}, "
                f"examen={self.__examen!r}, nb_fautes={self.__nb_fautes})")


class AutoEcole:
    """Classe principale gérant l'auto-école."""

    def __init__(self, nom: str):
        self.__nom = nom
        self.__eleves: list[Eleve] = []
        self.__cdroms: list[CDROM] = []
        self.__seances: list[Seance] = []
        self.__examens: list[Examen] = []

    @property
    def nom(self) -> str:
        return self.__nom

    def inscrire_eleve(self, eleve: Eleve):
        self.__eleves.append(eleve)

    def ajouter_cdrom(self, cdrom: CDROM):
        self.__cdroms.append(cdrom)

    def creer_seance(self, id_seance: int, date_seance: date,
                     heure: time, serie: Serie) -> Seance:
        seance = Seance(id_seance, date_seance, heure, serie)
        self.__seances.append(seance)
        return seance

    def enregistrer_participation(self, eleve: Eleve, seance: Seance,
                                  nb_fautes: int) -> ParticipationSeance:
        participation = ParticipationSeance(eleve, seance, nb_fautes)
        eleve.ajouter_participation(participation)
        return participation

    def eleves_eligible_examen(self) -> list[Eleve]:
        """Retourne les élèves pouvant se présenter au prochain examen."""
        return [e for e in self.__eleves if e.peut_passer_examen()]

    def eleves_ayant_echoue(self) -> list[Eleve]:
        """Retourne les élèves ayant échoué au moins une fois."""
        return [e for e in self.__eleves if e.a_echoue_examen()]

    def nb_moyen_fautes_serie(self, cdrom: CDROM, num_serie: int) -> Optional[float]:
        """Calcule le nombre moyen de fautes pour une série d'un CD-ROM donné."""
        serie = cdrom.get_serie(num_serie)
        if serie is None:
            return None
        fautes = []
        for seance in self.__seances:
            if seance.serie == serie:
                for eleve in self.__eleves:
                    for p in eleve._Eleve__participations:
                        if p.seance == seance:
                            fautes.append(p.nb_fautes)
        return sum(fautes) / len(fautes) if fautes else None

    def __str__(self) -> str:
        return f"AutoEcole('{self.__nom}', {len(self.__eleves)} élèves)"


if __name__ == '__main__':
    # --- Création du CD-ROM et des séries ---
    cd1 = CDROM(14, "Code Route Éditions")
    for i in range(1, 7):
        cd1.ajouter_serie(Serie(i, cd1))

    serie5 = cd1.get_serie(5)

    # Ajout de questions à la série 5
    for j in range(1, 41):
        q = Question(f"Question {j} sur la priorité", "droite", j % 3 + 1, "priorité")
        serie5.ajouter_question(q, j)

    # --- Création de l'auto-école et des élèves ---
    auto_ecole = AutoEcole("Conduite Express")

    e1 = Eleve(1, "Dupont", "Alice", "12 rue de la Paix, Paris", date(2000, 5, 20))
    e2 = Eleve(2, "Martin", "Bob", "5 av. Victor Hugo, Lyon", date(1999, 11, 3))
    e3 = Eleve(3, "Durand", "Clara", "8 bd Haussmann, Paris", date(2001, 2, 14))

    for e in [e1, e2, e3]:
        auto_ecole.inscrire_eleve(e)
    auto_ecole.ajouter_cdrom(cd1)

    # --- Séances ---
    seances = []
    for i, d in enumerate([
        date(2025, 1, 10), date(2025, 1, 17),
        date(2025, 1, 24), date(2025, 1, 31),
    ]):
        s = auto_ecole.creer_seance(i + 1, d, time(18, 0), serie5)
        seances.append(s)

    # --- Participations d'Alice (eligible : <= 5 fautes sur 4 dernières) ---
    fautes_alice = [3, 4, 2, 5]
    for seance, f in zip(seances, fautes_alice):
        auto_ecole.enregistrer_participation(e1, seance, f)

    # --- Participations de Bob (non éligible) ---
    fautes_bob = [8, 6, 7, 9]
    for seance, f in zip(seances, fautes_bob):
        auto_ecole.enregistrer_participation(e2, seance, f)

    # --- Participations de Clara (eligible) ---
    fautes_clara = [5, 4, 3, 5]
    for seance, f in zip(seances, fautes_clara):
        auto_ecole.enregistrer_participation(e3, seance, f)

    # --- Examen ---
    examen = Examen(1, date(2025, 2, 15))

    print("=== Élèves éligibles à l'examen ===")
    for e in auto_ecole.eleves_eligible_examen():
        print(f"  {e}")

    # Inscription des éligibles à l'examen
    r1 = examen.inscrire_eleve(e1, nb_fautes=4)   # reçue
    r3 = examen.inscrire_eleve(e3, nb_fautes=7)   # recalée

    print("\n=== Résultats de l'examen ===")
    for r in examen.resultats:
        print(f"  {r}")

    print("\n=== Élèves ayant échoué au moins une fois ===")
    for e in auto_ecole.eleves_ayant_echoue():
        print(f"  {e}")
