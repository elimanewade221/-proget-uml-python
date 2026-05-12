"""
Sujet 5 : Gestion des Masters.
Un Master est dirigé par un enseignant. Les enseignants peuvent être
Professeurs (HDR) ou Maîtres de conférences (thèse). Un Professeur peut
diriger un laboratoire. Des cours sont obligatoires ou optionnels dans un Master.
"""

from typing import Optional


class Enseignant:
    """
    Représente un enseignant identifié par son NUMEN
    (transmis par l'Éducation Nationale).
    """

    def __init__(self, numen: str, nom: str, prenom: str):
        self.__numen = numen
        self.__nom = nom
        self.__prenom = prenom

    @property
    def numen(self) -> str:
        return self.__numen

    @property
    def nom(self) -> str:
        return self.__nom

    @property
    def prenom(self) -> str:
        return self.__prenom

    def __str__(self) -> str:
        return f"{self.__class__.__name__}({self.__prenom} {self.__nom})"

    def __repr__(self) -> str:
        return (f"{self.__class__.__name__}(numen='{self.__numen}', "
                f"nom='{self.__nom}', prenom='{self.__prenom}')")

    def __eq__(self, other) -> bool:
        if not isinstance(other, Enseignant):
            return False
        return self.__numen == other.__numen

    def __hash__(self):
        return hash(self.__numen)


class Professeur(Enseignant):
    """
    Enseignant avec un titre HDR (Habilitation à Diriger des Recherches).
    Peut diriger un laboratoire.
    """

    def __init__(self, numen: str, nom: str, prenom: str, titre_hdr: str):
        super().__init__(numen, nom, prenom)
        self.__titre_hdr = titre_hdr
        self.__laboratoire: Optional['Laboratoire'] = None

    @property
    def titre_hdr(self) -> str:
        return self.__titre_hdr

    @property
    def laboratoire(self) -> Optional['Laboratoire']:
        return self.__laboratoire

    @laboratoire.setter
    def laboratoire(self, labo: Optional['Laboratoire']):
        self.__laboratoire = labo

    def __repr__(self) -> str:
        return (f"Professeur(numen='{self.numen}', nom='{self.nom}', "
                f"prenom='{self.prenom}', hdr='{self.__titre_hdr}')")


class MaitreDeConferences(Enseignant):
    """
    Enseignant avec un titre de thèse (Docteur).
    """

    def __init__(self, numen: str, nom: str, prenom: str, titre_these: str):
        super().__init__(numen, nom, prenom)
        self.__titre_these = titre_these

    @property
    def titre_these(self) -> str:
        return self.__titre_these

    def __repr__(self) -> str:
        return (f"MaitreDeConferences(numen='{self.numen}', nom='{self.nom}', "
                f"prenom='{self.prenom}', these='{self.__titre_these}')")


class Laboratoire:
    """Laboratoire de recherche dirigé par un Professeur."""

    def __init__(self, nom: str, directeur: Professeur):
        self.__nom = nom
        self.__directeur = directeur
        directeur.laboratoire = self

    @property
    def nom(self) -> str:
        return self.__nom

    @property
    def directeur(self) -> Professeur:
        return self.__directeur

    @directeur.setter
    def directeur(self, prof: Professeur):
        self.__directeur = prof
        prof.laboratoire = self

    def __str__(self) -> str:
        return f"Laboratoire('{self.__nom}', dirigé par {self.__directeur})"

    def __repr__(self) -> str:
        return f"Laboratoire(nom='{self.__nom}', directeur={self.__directeur!r})"


class Cours:
    """Représente un cours caractérisé par un intitulé."""

    def __init__(self, intitule: str):
        self.__intitule = intitule

    @property
    def intitule(self) -> str:
        return self.__intitule

    def __str__(self) -> str:
        return f"Cours('{self.__intitule}')"

    def __repr__(self) -> str:
        return f"Cours(intitule='{self.__intitule}')"

    def __eq__(self, other) -> bool:
        if not isinstance(other, Cours):
            return False
        return self.__intitule == other.__intitule

    def __hash__(self):
        return hash(self.__intitule)


class InscriptionCours:
    """Association entre un Cours et un Master (obligatoire ou optionnel)."""

    def __init__(self, cours: Cours, master: 'Master', obligatoire: bool):
        self.__cours = cours
        self.__master = master
        self.__obligatoire = obligatoire

    @property
    def cours(self) -> Cours:
        return self.__cours

    @property
    def master(self) -> 'Master':
        return self.__master

    @property
    def obligatoire(self) -> bool:
        return self.__obligatoire

    def __str__(self) -> str:
        statut = "obligatoire" if self.__obligatoire else "optionnel"
        return f"{self.__cours} est {statut} dans {self.__master}"

    def __repr__(self) -> str:
        return (f"InscriptionCours(cours={self.__cours!r}, "
                f"master={self.__master.nom!r}, obligatoire={self.__obligatoire})")


class Master:
    """
    Représente un Master dirigé par un enseignant.
    Contient des cours obligatoires et optionnels.
    """

    def __init__(self, nom: str, directeur: Enseignant):
        self.__nom = nom
        self.__directeur = directeur
        self.__inscriptions: list[InscriptionCours] = []

    @property
    def nom(self) -> str:
        return self.__nom

    @property
    def directeur(self) -> Enseignant:
        return self.__directeur

    @directeur.setter
    def directeur(self, enseignant: Enseignant):
        self.__directeur = enseignant

    @property
    def cours_obligatoires(self) -> list[Cours]:
        return [i.cours for i in self.__inscriptions if i.obligatoire]

    @property
    def cours_optionnels(self) -> list[Cours]:
        return [i.cours for i in self.__inscriptions if not i.obligatoire]

    @property
    def tous_les_cours(self) -> list[Cours]:
        return [i.cours for i in self.__inscriptions]

    def ajouter_cours_obligatoire(self, cours: Cours):
        """Ajoute un cours obligatoire pour ce Master."""
        if cours not in self.tous_les_cours:
            self.__inscriptions.append(InscriptionCours(cours, self, True))

    def ajouter_cours_optionnel(self, cours: Cours):
        """Ajoute un cours optionnel pour ce Master."""
        if cours not in self.tous_les_cours:
            self.__inscriptions.append(InscriptionCours(cours, self, False))

    def est_cours_obligatoire(self, cours: Cours) -> bool:
        return cours in self.cours_obligatoires

    def __str__(self) -> str:
        return f"Master('{self.__nom}', dirigé par {self.__directeur})"

    def __repr__(self) -> str:
        return (f"Master(nom='{self.__nom}', "
                f"directeur={self.__directeur!r})")


class SystemeMasters:
    """Classe principale pour gérer l'ensemble des masters."""

    def __init__(self):
        self.__enseignants: list[Enseignant] = []
        self.__masters: list[Master] = []
        self.__cours: list[Cours] = []
        self.__labos: list[Laboratoire] = []

    def ajouter_enseignant(self, enseignant: Enseignant):
        self.__enseignants.append(enseignant)

    def ajouter_master(self, master: Master):
        self.__masters.append(master)

    def ajouter_cours(self, cours: Cours):
        self.__cours.append(cours)

    def ajouter_laboratoire(self, labo: Laboratoire):
        self.__labos.append(labo)

    def cours_dans_plusieurs_masters(self, cours: Cours) -> list[Master]:
        """Retourne les masters où ce cours apparaît (obligatoire ou optionnel)."""
        return [m for m in self.__masters if cours in m.tous_les_cours]

    def masters_par_directeur(self, enseignant: Enseignant) -> list[Master]:
        return [m for m in self.__masters if m.directeur == enseignant]

    def afficher_programme_master(self, master: Master):
        print(f"\n=== Programme du {master.nom} ===")
        print(f"  Directeur : {master.directeur}")
        print("  Cours obligatoires :")
        for c in master.cours_obligatoires:
            print(f"    - {c}")
        print("  Cours optionnels :")
        for c in master.cours_optionnels:
            print(f"    - {c}")

    def __str__(self) -> str:
        return (f"SystemeMasters({len(self.__masters)} masters, "
                f"{len(self.__enseignants)} enseignants)")


if __name__ == '__main__':
    # --- Création des enseignants ---
    prof1 = Professeur("NM001", "Durand", "Pierre",
                       "HDR en Systèmes d'Information")
    prof2 = Professeur("NM002", "Lefebvre", "Hélène",
                       "HDR en Intelligence Artificielle")
    mdc1 = MaitreDeConferences("NM003", "Moreau", "Thomas",
                                "Thèse en Bases de Données")
    mdc2 = MaitreDeConferences("NM004", "Simon", "Claire",
                                "Thèse en Réseaux")

    # --- Laboratoires ---
    labo_si = Laboratoire("LABO-SI", prof1)
    labo_ia = Laboratoire("LABO-IA", prof2)

    # --- Cours ---
    uml = Cours("UML et Modélisation")
    bdd = Cours("Bases de Données Avancées")
    ia = Cours("Intelligence Artificielle")
    reseaux = Cours("Réseaux et Protocoles")
    devweb = Cours("Développement Web")
    algo = Cours("Algorithmique Avancée")

    # --- Masters ---
    m_miage_if = Master("MIAGE-IF", prof1)
    m_miage_sitn = Master("MIAGE-SITN", mdc2)
    m_ia = Master("Master IA", prof2)

    # Cours pour MIAGE-IF
    m_miage_if.ajouter_cours_obligatoire(uml)
    m_miage_if.ajouter_cours_obligatoire(bdd)
    m_miage_if.ajouter_cours_obligatoire(algo)
    m_miage_if.ajouter_cours_optionnel(ia)
    m_miage_if.ajouter_cours_optionnel(devweb)

    # Cours pour MIAGE-SITN
    m_miage_sitn.ajouter_cours_obligatoire(uml)
    m_miage_sitn.ajouter_cours_obligatoire(reseaux)
    m_miage_sitn.ajouter_cours_optionnel(bdd)

    # Cours pour Master IA
    m_ia.ajouter_cours_obligatoire(ia)
    m_ia.ajouter_cours_obligatoire(algo)
    m_ia.ajouter_cours_optionnel(bdd)

    # --- Système ---
    systeme = SystemeMasters()
    for e in [prof1, prof2, mdc1, mdc2]:
        systeme.ajouter_enseignant(e)
    for m in [m_miage_if, m_miage_sitn, m_ia]:
        systeme.ajouter_master(m)
    for c in [uml, bdd, ia, reseaux, devweb, algo]:
        systeme.ajouter_cours(c)
    for l in [labo_si, labo_ia]:
        systeme.ajouter_laboratoire(l)

    print(systeme)

    # --- Affichage des programmes ---
    systeme.afficher_programme_master(m_miage_if)
    systeme.afficher_programme_master(m_miage_sitn)
    systeme.afficher_programme_master(m_ia)

    # --- Cours dans plusieurs masters ---
    print("\n=== Cours apparaissant dans plusieurs masters ===")
    for cours in [uml, bdd, ia, algo]:
        masters = systeme.cours_dans_plusieurs_masters(cours)
        if len(masters) > 1:
            noms = ", ".join(m.nom for m in masters)
            print(f"  {cours} -> {noms}")

    # --- Laboratoires ---
    print("\n=== Laboratoires ===")
    print(f"  {labo_si}")
    print(f"  {labo_ia}")

    # --- Polymorphisme ---
    print("\n=== Enseignants (polymorphisme) ===")
    for e in [prof1, prof2, mdc1, mdc2]:
        print(f"  {e!r}")
