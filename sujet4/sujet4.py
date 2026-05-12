"""
Sujet 4 : Sécurité sociale — Gestion des patients, médecins généralistes et spécialistes.

Hiérarchie :
  Personne
  ├── Assure
  └── Medecin (peut aussi être Assure via MedecinAssure)
       ├── Generaliste
       └── Specialiste
"""

from datetime import date
from typing import Optional


class Personne:
    """Classe de base représentant une personne."""

    def __init__(self, nom: str, prenom: str, date_naissance: date):
        self.__nom = nom
        self.__prenom = prenom
        self.__date_naissance = date_naissance

    @property
    def nom(self) -> str:
        return self.__nom

    @property
    def prenom(self) -> str:
        return self.__prenom

    @property
    def date_naissance(self) -> date:
        return self.__date_naissance

    def __str__(self) -> str:
        return f"{self.__class__.__name__}({self.__prenom} {self.__nom})"

    def __repr__(self) -> str:
        return (f"{self.__class__.__name__}(nom='{self.__nom}', "
                f"prenom='{self.__prenom}', naissance={self.__date_naissance})")


class Assure(Personne):
    """
    Représente un assuré social.
    Peut avoir un médecin traitant (généraliste) ou pas.
    """

    def __init__(self, nom: str, prenom: str, date_naissance: date,
                 numero_ss: str):
        Personne.__init__(self, nom, prenom, date_naissance)
        self.__numero_ss = numero_ss
        self.__medecin_traitant: Optional['Generaliste'] = None

    @property
    def numero_ss(self) -> str:
        return self.__numero_ss

    @property
    def medecin_traitant(self) -> Optional['Generaliste']:
        return self.__medecin_traitant

    @medecin_traitant.setter
    def medecin_traitant(self, medecin: Optional['Generaliste']):
        self.__medecin_traitant = medecin

    def __repr__(self) -> str:
        return (f"Assure(nom='{self.nom}', prenom='{self.prenom}', "
                f"num_ss='{self.__numero_ss}')")


class Medecin(Personne):
    """
    Représente un médecin. Abstrait — instancier Generaliste ou Specialiste.
    """

    def __init__(self, nom: str, prenom: str, date_naissance: date,
                 numero_rpps: str, specialite: str):
        Personne.__init__(self, nom, prenom, date_naissance)
        self.__numero_rpps = numero_rpps
        self.__specialite = specialite

    @property
    def numero_rpps(self) -> str:
        return self.__numero_rpps

    @property
    def specialite(self) -> str:
        return self.__specialite

    def enregistrer_feuille_maladie(self, patient: Assure,
                                    date_feuille: date) -> 'FeuilleMaladie':
        return FeuilleMaladie(patient, self, date_feuille)

    def prescrire_medicaments(self, consultation: 'Consultation',
                              medicaments: list[str]) -> 'PrescriptionMedicament':
        return PrescriptionMedicament(consultation, medicaments)

    def __repr__(self) -> str:
        return (f"{self.__class__.__name__}(nom='{self.nom}', "
                f"prenom='{self.prenom}', rpps='{self.__numero_rpps}')")


class MedecinAssure(Medecin, Assure):
    """
    Un médecin qui est aussi assuré (médecin malade).
    Utilise l'héritage multiple Python (MRO).
    """

    def __init__(self, nom: str, prenom: str, date_naissance: date,
                 numero_rpps: str, specialite: str, numero_ss: str):
        Medecin.__init__(self, nom, prenom, date_naissance, numero_rpps, specialite)
        Assure.__init__(self, nom, prenom, date_naissance, numero_ss)

    def __repr__(self) -> str:
        return (f"MedecinAssure(nom='{self.nom}', prenom='{self.prenom}', "
                f"rpps='{self.numero_rpps}', ss='{self.numero_ss}')")


class Generaliste(Medecin):
    """
    Médecin généraliste. Ne peut pas être spécialiste.
    Peut prescrire des consultations chez un spécialiste.
    """

    def __init__(self, nom: str, prenom: str, date_naissance: date,
                 numero_rpps: str):
        super().__init__(nom, prenom, date_naissance, numero_rpps, "Médecine Générale")

    def consulter(self, patient: Assure, date_consultation: date) -> 'Consultation':
        return Consultation(date_consultation, patient, self)

    def prescrire_consultation_specialiste(
            self, consultation: 'Consultation',
            specialiste: 'Specialiste') -> 'PrescriptionSpecialiste':
        return PrescriptionSpecialiste(consultation, specialiste)

    def __repr__(self) -> str:
        return f"Generaliste(nom='{self.nom}', prenom='{self.prenom}')"


class Specialiste(Medecin):
    """
    Médecin spécialiste. Ne peut pas être généraliste.
    """

    def __init__(self, nom: str, prenom: str, date_naissance: date,
                 numero_rpps: str, domaine: str):
        super().__init__(nom, prenom, date_naissance, numero_rpps, domaine)

    def __repr__(self) -> str:
        return (f"Specialiste(nom='{self.nom}', prenom='{self.prenom}', "
                f"domaine='{self.specialite}')")


class Consultation:
    """Représente une consultation d'un patient chez un généraliste."""

    def __init__(self, date_consultation: date, patient: Assure,
                 generaliste: Generaliste):
        self.__date_consultation = date_consultation
        self.__patient = patient
        self.__generaliste = generaliste
        self.__prescriptions_specialiste: list['PrescriptionSpecialiste'] = []
        self.__prescriptions_medicaments: list['PrescriptionMedicament'] = []

    @property
    def date_consultation(self) -> date:
        return self.__date_consultation

    @property
    def patient(self) -> Assure:
        return self.__patient

    @property
    def generaliste(self) -> Generaliste:
        return self.__generaliste

    @property
    def prescriptions_specialiste(self) -> list['PrescriptionSpecialiste']:
        return list(self.__prescriptions_specialiste)

    def ajouter_prescription_specialiste(self, ps: 'PrescriptionSpecialiste'):
        self.__prescriptions_specialiste.append(ps)

    def ajouter_prescription_medicament(self, pm: 'PrescriptionMedicament'):
        self.__prescriptions_medicaments.append(pm)

    def __str__(self) -> str:
        return (f"Consultation({self.__patient} chez {self.__generaliste} "
                f"le {self.__date_consultation})")

    def __repr__(self) -> str:
        return (f"Consultation(date={self.__date_consultation}, "
                f"patient={self.__patient!r}, generaliste={self.__generaliste!r})")


class PrescriptionSpecialiste:
    """Prescription d'une consultation chez un spécialiste."""

    def __init__(self, consultation: Consultation, specialiste: Specialiste):
        self.__consultation = consultation
        self.__specialiste = specialiste
        consultation.ajouter_prescription_specialiste(self)

    @property
    def consultation(self) -> Consultation:
        return self.__consultation

    @property
    def specialiste(self) -> Specialiste:
        return self.__specialiste

    def __str__(self) -> str:
        return f"PrescriptionSpecialiste({self.__specialiste} suite à {self.__consultation})"

    def __repr__(self) -> str:
        return (f"PrescriptionSpecialiste(consultation={self.__consultation!r}, "
                f"specialiste={self.__specialiste!r})")


class PrescriptionMedicament:
    """Liste de médicaments prescrits lors d'une consultation."""

    def __init__(self, consultation: Consultation, medicaments: list[str]):
        self.__consultation = consultation
        self.__medicaments = medicaments
        consultation.ajouter_prescription_medicament(self)

    @property
    def consultation(self) -> Consultation:
        return self.__consultation

    @property
    def medicaments(self) -> list[str]:
        return list(self.__medicaments)

    def __str__(self) -> str:
        return f"PrescriptionMedicament({', '.join(self.__medicaments)})"

    def __repr__(self) -> str:
        return f"PrescriptionMedicament(medicaments={self.__medicaments})"


class FeuilleMaladie:
    """Feuille de maladie associant un patient et son médecin."""

    def __init__(self, patient: Assure, medecin: Medecin, date_feuille: date):
        self.__patient = patient
        self.__medecin = medecin
        self.__date_feuille = date_feuille
        self.__remboursements: list['Remboursement'] = []

    @property
    def patient(self) -> Assure:
        return self.__patient

    @property
    def medecin(self) -> Medecin:
        return self.__medecin

    @property
    def date_feuille(self) -> date:
        return self.__date_feuille

    @property
    def remboursements(self) -> list['Remboursement']:
        return list(self.__remboursements)

    def ajouter_remboursement(self, remboursement: 'Remboursement'):
        self.__remboursements.append(remboursement)

    def __str__(self) -> str:
        return (f"FeuilleMaladie({self.__patient} / "
                f"{self.__medecin} — {self.__date_feuille})")

    def __repr__(self) -> str:
        return (f"FeuilleMaladie(patient={self.__patient!r}, "
                f"medecin={self.__medecin!r}, date={self.__date_feuille})")


class Remboursement:
    """Représente le remboursement d'une feuille de maladie."""

    def __init__(self, feuille: FeuilleMaladie, montant: float, date_remb: date):
        if montant < 0:
            raise ValueError("Le montant du remboursement doit être positif.")
        self.__feuille = feuille
        self.__montant = montant
        self.__date_remb = date_remb
        feuille.ajouter_remboursement(self)

    @property
    def feuille(self) -> FeuilleMaladie:
        return self.__feuille

    @property
    def montant(self) -> float:
        return self.__montant

    @property
    def date_remb(self) -> date:
        return self.__date_remb

    def __str__(self) -> str:
        return f"Remboursement({self.__montant:.2f}€ — {self.__date_remb})"

    def __repr__(self) -> str:
        return (f"Remboursement(montant={self.__montant}, "
                f"date={self.__date_remb})")


class OrganismeSecuriteSociale:
    """Représente l'organisme de sécurité sociale."""

    def __init__(self, nom: str):
        self.__nom = nom
        self.__assures: list[Assure] = []
        self.__medecins: list[Medecin] = []
        self.__feuilles: list[FeuilleMaladie] = []

    def inscrire_assure(self, assure: Assure):
        self.__assures.append(assure)

    def enregistrer_medecin(self, medecin: Medecin):
        self.__medecins.append(medecin)

    def enregistrer_medecin_traitant(self, assure: Assure, generaliste: Generaliste):
        assure.medecin_traitant = generaliste

    def enregistrer_feuille(self, feuille: FeuilleMaladie):
        self.__feuilles.append(feuille)

    def effectuer_remboursement(self, feuille: FeuilleMaladie,
                                montant: float, date_remb: date) -> Remboursement:
        remb = Remboursement(feuille, montant, date_remb)
        return remb

    def __str__(self) -> str:
        return (f"OrganismeSecuriteSociale('{self.__nom}', "
                f"{len(self.__assures)} assurés, {len(self.__medecins)} médecins)")


if __name__ == '__main__':
    # --- Création de l'organisme ---
    cnam = OrganismeSecuriteSociale("CNAM")

    # --- Médecins ---
    g1 = Generaliste("Bernard", "Paul", date(1970, 3, 12), "RPPS001")
    g2 = Generaliste("Petit", "Marie", date(1975, 7, 22), "RPPS002")
    sp1 = Specialiste("Dupont", "Luc", date(1968, 11, 5), "RPPS003", "Cardiologie")
    sp2 = Specialiste("Moreau", "Sophie", date(1972, 1, 30), "RPPS004", "Neurologie")

    for m in [g1, g2, sp1, sp2]:
        cnam.enregistrer_medecin(m)

    # --- Assuré (médecin aussi malade = MedecinAssure) ---
    medecin_malade = MedecinAssure("Leroy", "Jean", date(1965, 8, 14),
                                   "RPPS005", "Médecine Générale", "SS123456789")
    cnam.enregistrer_medecin(medecin_malade)
    cnam.inscrire_assure(medecin_malade)

    # --- Assurés simples ---
    a1 = Assure("Durand", "Alice", date(1990, 5, 20), "SS987654321")
    a2 = Assure("Martin", "Bob", date(1985, 2, 11), "SS111222333")

    for a in [a1, a2]:
        cnam.inscrire_assure(a)

    # --- Enregistrement des médecins traitants ---
    cnam.enregistrer_medecin_traitant(a1, g1)
    cnam.enregistrer_medecin_traitant(a2, g1)

    # --- Consultation ---
    print("=== Consultation d'Alice chez Dr Bernard ===")
    consultation = g1.consulter(a1, date(2025, 2, 10))
    print(f"  {consultation}")

    # --- Prescription médicaments ---
    pm = g1.prescrire_medicaments(consultation, ["Doliprane", "Amoxicilline"])
    print(f"  {pm}")

    # --- Prescription spécialiste ---
    ps = g1.prescrire_consultation_specialiste(consultation, sp1)
    print(f"  {ps}")

    # --- Feuille de maladie et remboursement ---
    feuille = g1.enregistrer_feuille_maladie(a1, date(2025, 2, 10))
    cnam.enregistrer_feuille(feuille)
    remb = cnam.effectuer_remboursement(feuille, 23.0, date(2025, 2, 20))
    print(f"\n{feuille}")
    print(f"  {remb}")

    print(f"\n{cnam}")
    print(f"\nMédecin traitant d'Alice : {a1.medecin_traitant}")

    # --- Polymorphisme ---
    print("\n=== Types de médecins ===")
    tous_medecins = [g1, g2, sp1, sp2, medecin_malade]
    for m in tous_medecins:
        print(f"  {m!r}")
