"""
Sujet 3 : Gestion des revues et des articles.
"""

from typing import Optional


class Auteur:
    """
    Représente un auteur identifié par son numéro de carte professionnelle.
    Un auteur est employé par une revue principale mais peut écrire dans d'autres.
    """

    def __init__(self, carte_pro: str, nom: str, prenom: str):
        self.__carte_pro = carte_pro
        self.__nom = nom
        self.__prenom = prenom
        self.__revue_employeur: Optional['Revue'] = None

    @property
    def carte_pro(self) -> str:
        return self.__carte_pro

    @property
    def nom(self) -> str:
        return self.__nom

    @property
    def prenom(self) -> str:
        return self.__prenom

    @property
    def revue_employeur(self) -> Optional['Revue']:
        return self.__revue_employeur

    @revue_employeur.setter
    def revue_employeur(self, revue: 'Revue'):
        self.__revue_employeur = revue

    def __str__(self) -> str:
        return f"Auteur({self.__prenom} {self.__nom})"

    def __repr__(self) -> str:
        return (f"Auteur(carte_pro='{self.__carte_pro}', nom='{self.__nom}', "
                f"prenom='{self.__prenom}')")

    def __eq__(self, other) -> bool:
        if not isinstance(other, Auteur):
            return False
        return self.__carte_pro == other.__carte_pro

    def __hash__(self):
        return hash(self.__carte_pro)


class Revue:
    """
    Représente une revue caractérisée par un nom et un rédacteur en chef.
    Le rédacteur en chef est un auteur employé par la revue.
    """

    def __init__(self, nom: str):
        self.__nom = nom
        self.__redacteur_en_chef: Optional[Auteur] = None
        self.__auteurs: list[Auteur] = []
        self.__numeros: list['Numero'] = []

    @property
    def nom(self) -> str:
        return self.__nom

    @property
    def redacteur_en_chef(self) -> Optional[Auteur]:
        return self.__redacteur_en_chef

    @redacteur_en_chef.setter
    def redacteur_en_chef(self, auteur: Auteur):
        if auteur not in self.__auteurs:
            raise ValueError("Le rédacteur en chef doit être un auteur employé par la revue.")
        self.__redacteur_en_chef = auteur

    def engager_auteur(self, auteur: Auteur):
        if auteur not in self.__auteurs:
            self.__auteurs.append(auteur)
            auteur.revue_employeur = self

    def ajouter_numero(self, numero: 'Numero'):
        self.__numeros.append(numero)

    @property
    def numeros(self) -> list['Numero']:
        return list(self.__numeros)

    @property
    def auteurs(self) -> list[Auteur]:
        return list(self.__auteurs)

    def nb_numeros_par_annee(self, annee: int) -> int:
        return sum(1 for n in self.__numeros if n.annee == annee)

    def __str__(self) -> str:
        return f"Revue('{self.__nom}')"

    def __repr__(self) -> str:
        return f"Revue(nom='{self.__nom}')"

    def __eq__(self, other) -> bool:
        if not isinstance(other, Revue):
            return False
        return self.__nom == other.__nom

    def __hash__(self):
        return hash(self.__nom)


class Numero:
    """
    Représente un numéro d'une revue.
    Identifié par son numéro ET l'année (ex. n°12 de 2009 ≠ n°12 de 2010).
    """

    def __init__(self, numero: int, annee: int, revue: Revue):
        self.__numero = numero
        self.__annee = annee
        self.__revue = revue
        self.__articles: list['Article'] = []
        revue.ajouter_numero(self)

    @property
    def numero(self) -> int:
        return self.__numero

    @property
    def annee(self) -> int:
        return self.__annee

    @property
    def revue(self) -> Revue:
        return self.__revue

    @property
    def articles(self) -> list['Article']:
        return list(self.__articles)

    def ajouter_article(self, article: 'Article'):
        # Un article ne peut apparaître qu'une fois par revue
        for a in self.__articles:
            if a == article:
                raise ValueError(f"L'article '{article.titre}' est déjà dans ce numéro.")
        for n in self.__revue.numeros:
            if n != self and article in n.articles:
                raise ValueError(
                    f"L'article '{article.titre}' apparaît déjà dans un autre numéro "
                    f"de la revue '{self.__revue.nom}'."
                )
        self.__articles.append(article)
        article._ajouter_numero(self)

    def get_auteurs(self) -> list[Auteur]:
        """Retourne tous les auteurs ayant publié dans ce numéro."""
        auteurs = set()
        for article in self.__articles:
            auteurs.update(article.auteurs)
        return list(auteurs)

    def __str__(self) -> str:
        return f"Numero(n°{self.__numero} de {self.__revue.nom} — {self.__annee})"

    def __repr__(self) -> str:
        return (f"Numero(numero={self.__numero}, annee={self.__annee}, "
                f"revue={self.__revue!r})")


class Article:
    """
    Représente un article avec un titre et un contenu.
    Peut apparaître dans plusieurs revues différentes,
    mais jamais dans plusieurs numéros d'une même revue.
    """

    def __init__(self, titre: str, contenu: str):
        self.__titre = titre
        self.__contenu = contenu
        self.__auteurs: list[Auteur] = []
        self.__numeros: list[Numero] = []

    @property
    def titre(self) -> str:
        return self.__titre

    @property
    def contenu(self) -> str:
        return self.__contenu

    @property
    def auteurs(self) -> list[Auteur]:
        return list(self.__auteurs)

    @property
    def numeros(self) -> list[Numero]:
        return list(self.__numeros)

    def ajouter_auteur(self, auteur: Auteur):
        if auteur not in self.__auteurs:
            self.__auteurs.append(auteur)

    def _ajouter_numero(self, numero: Numero):
        if numero not in self.__numeros:
            self.__numeros.append(numero)

    def nb_revues_differentes(self) -> int:
        """Retourne le nombre de revues différentes dans lesquelles l'article est paru."""
        revues = {n.revue for n in self.__numeros}
        return len(revues)

    def __str__(self) -> str:
        return f"Article('{self.__titre}')"

    def __repr__(self) -> str:
        return f"Article(titre='{self.__titre}')"

    def __eq__(self, other) -> bool:
        if not isinstance(other, Article):
            return False
        return self.__titre == other.__titre

    def __hash__(self):
        return hash(self.__titre)


class SystemeRevues:
    """Classe principale pour gérer les revues et répondre aux requêtes."""

    def __init__(self):
        self.__revues: list[Revue] = []
        self.__articles: list[Article] = []

    def ajouter_revue(self, revue: Revue):
        self.__revues.append(revue)

    def ajouter_article(self, article: Article):
        self.__articles.append(article)

    def articles_dans_plusieurs_revues(self) -> list[Article]:
        """Retourne les articles parus dans au moins 2 revues différentes."""
        return [a for a in self.__articles if a.nb_revues_differentes() >= 2]

    def auteurs_du_numero(self, revue: Revue, num: int, annee: int) -> list[Auteur]:
        """Retourne les auteurs ayant publié dans le numéro 'num' d'une revue pour une année."""
        for n in revue.numeros:
            if n.numero == num and n.annee == annee:
                return n.get_auteurs()
        return []

    def nb_numeros_revue_annee(self, revue: Revue, annee: int) -> int:
        return revue.nb_numeros_par_annee(annee)

    def __str__(self) -> str:
        return f"SystemeRevues({len(self.__revues)} revues, {len(self.__articles)} articles)"


if __name__ == '__main__':
    # --- Création des auteurs ---
    a1 = Auteur("CP001", "Turing", "Alan")
    a2 = Auteur("CP002", "Knuth", "Donald")
    a3 = Auteur("CP003", "Dijkstra", "Edsger")
    a4 = Auteur("CP004", "Torvalds", "Linus")

    # --- Création des revues ---
    r_linux = Revue("Linux Magazine")
    r_histoire = Revue("L'Histoire")
    r_science = Revue("Pour la Science")

    # --- Engagement des auteurs ---
    r_linux.engager_auteur(a4)
    r_linux.engager_auteur(a1)
    r_linux.redacteur_en_chef = a4

    r_histoire.engager_auteur(a2)
    r_histoire.engager_auteur(a3)
    r_histoire.redacteur_en_chef = a2

    r_science.engager_auteur(a1)
    r_science.engager_auteur(a3)
    r_science.redacteur_en_chef = a3

    # --- Création des numéros ---
    n_linux_12_2009 = Numero(12, 2009, r_linux)
    n_linux_12_2010 = Numero(12, 2010, r_linux)
    n_linux_1_2010 = Numero(1, 2010, r_linux)
    n_histoire_3_2010 = Numero(3, 2010, r_histoire)
    n_science_5_2010 = Numero(5, 2010, r_science)

    # --- Création des articles ---
    art1 = Article("Introduction au kernel Linux",
                   "Contenu sur le noyau Linux...")
    art1.ajouter_auteur(a4)

    art2 = Article("Algorithmes de tri",
                   "Analyse comparative des algorithmes...")
    art2.ajouter_auteur(a2)
    art2.ajouter_auteur(a1)

    art3 = Article("Histoire de l'informatique",
                   "Depuis les années 1940...")
    art3.ajouter_auteur(a1)

    art4 = Article("Graphes et chemins courts",
                   "Algorithme de Dijkstra...")
    art4.ajouter_auteur(a3)

    # --- Publication des articles ---
    n_linux_12_2009.ajouter_article(art1)
    n_linux_12_2009.ajouter_article(art2)
    n_linux_12_2010.ajouter_article(art3)

    # art2 paraît aussi dans une autre revue (Pour la Science)
    n_science_5_2010.ajouter_article(art2)
    n_science_5_2010.ajouter_article(art4)

    n_histoire_3_2010.ajouter_article(art3)   # art3 dans L'Histoire aussi
    n_histoire_3_2010.ajouter_article(art4)

    # --- Système global ---
    systeme = SystemeRevues()
    for r in [r_linux, r_histoire, r_science]:
        systeme.ajouter_revue(r)
    for a in [art1, art2, art3, art4]:
        systeme.ajouter_article(a)

    # --- Requêtes ---
    print(f"Numéros de Linux Magazine en 2010 : "
          f"{systeme.nb_numeros_revue_annee(r_linux, 2010)}")

    print("\nArticles parus dans au moins 2 revues différentes :")
    for a in systeme.articles_dans_plusieurs_revues():
        print(f"  {a} ({a.nb_revues_differentes()} revues)")

    print("\nAuteurs du numéro 3 de L'Histoire en 2010 :")
    for aut in systeme.auteurs_du_numero(r_histoire, 3, 2010):
        print(f"  {aut}")
