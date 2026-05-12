# Projet UML et POO Python

Rendu sur GitHub : @pape1283

## Structure du projet

```
proget uml et python/
├── sujet1/   — Gestion des projets étudiants
├── sujet2/   — Auto-école (code de la route)
├── sujet3/   — Revues et articles
├── sujet4/   — Sécurité sociale
└── sujet5/   — Gestion des Masters
```

Chaque dossier contient :
| Fichier | Description |
|---|---|
| `sujetN.py` | Implémentation Python (POO) |
| `class_diagram.puml` + `.png` | Diagramme de classes UML |
| `use_case.puml` + `.png` | Diagramme de cas d'utilisation |
| `sequence.puml` + `.png` | Diagrammes de séquences |

## Critères respectés

- **Encapsulation** : attributs privés (`__attr`) + propriétés (`@property`)
- **Héritage** : `class Enfant(Parent)` fidèle aux diagrammes de classes
- **Polymorphisme** : `__str__`, `__repr__` surchargés dans chaque classe
- **Cohérence UML/code** : une classe UML = une classe Python, une relation = une association Python
- **Programme principal** : `if __name__ == '__main__'` avec tests dans chaque fichier

## Sujets

### Sujet 1 — Gestion des projets étudiants
Classes : `Formation`, `Etudiant`, `Projet`, `Binome`, `GestionProjets`  
Note finale calculée (non stockée) = moyenne(rapport, soutenance) − pénalité de retard

### Sujet 2 — Auto-école
Classes : `CDROM`, `Serie`, `Question`, `Eleve`, `Seance`, `ParticipationSeance`, `Examen`, `ResultatExamen`, `AutoEcole`  
Logique : éligibilité examen = 4 dernières séances avec ≤ 5 fautes

### Sujet 3 — Revues et articles
Classes : `Auteur`, `Revue`, `Numero`, `Article`, `SystemeRevues`  
Contrainte : un article ne peut pas paraître dans 2 numéros d'une même revue

### Sujet 4 — Sécurité sociale
Classes : `Personne`, `Assure`, `Medecin`, `MedecinAssure`, `Generaliste`, `Specialiste`, `Consultation`, `FeuilleMaladie`, `Remboursement`  
Héritage multiple : `MedecinAssure(Medecin, Assure)` — médecin pouvant être assuré

### Sujet 5 — Gestion des Masters
Classes : `Enseignant`, `Professeur`, `MaitreDeConferences`, `Laboratoire`, `Cours`, `InscriptionCours`, `Master`, `SystemeMasters`  
Cours obligatoires / optionnels modélisés via `InscriptionCours`

## Exécution

```bash
python sujet1/sujet1.py
python sujet2/sujet2.py
python sujet3/sujet3.py
python sujet4/sujet4.py
python sujet5/sujet5.py
```
