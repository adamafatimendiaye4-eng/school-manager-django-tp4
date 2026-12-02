from students.models import Student
from teachers.models import Teacher

etudiants = [
    {"first_name": "Awa", "last_name": "Diop", "email": "awa.diop@ecole.sn", "classe": "L1", "active": True},
    {"first_name": "Moussa", "last_name": "Fall", "email": "moussa.fall@ecole.sn", "classe": "L2", "active": True},
    {"first_name": "Fatou", "last_name": "Ndiaye", "email": "fatou.ndiaye@ecole.sn", "classe": "L1", "active": False},
    {"first_name": "Ibrahima", "last_name": "Sow", "email": "ibrahima.sow@ecole.sn", "classe": "L3", "active": True},
    {"first_name": "Mariama", "last_name": "Ba", "email": "mariama.ba@ecole.sn", "classe": "L2", "active": True},
    {"first_name": "Ousmane", "last_name": "Cissé", "email": "ousmane.cisse@ecole.sn", "classe": "L3", "active": True},
]

for etudiant in etudiants:
    Student.objects.update_or_create(
        email=etudiant["email"],
        defaults=etudiant
    )

enseignants = [
    {"first_name": "Mamadou", "last_name": "Ba", "email": "mamadou.ba@ecole.sn", "subject": "Mathématiques"},
    {"first_name": "Aïssatou", "last_name": "Sy", "email": "aissatou.sy@ecole.sn", "subject": "Informatique"},
    {"first_name": "Cheikh", "last_name": "Diallo", "email": "cheikh.diallo@ecole.sn", "subject": "Anglais"},
]

for enseignant in enseignants:
    Teacher.objects.update_or_create(
        email=enseignant["email"],
        defaults=enseignant
    )

print("Données créées avec succès !")
print("Nombre d'étudiants :", Student.objects.count())
print("Nombre d'enseignants :", Teacher.objects.count())