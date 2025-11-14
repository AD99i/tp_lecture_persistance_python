from Pingouin import Pingouin, Base
from sqlalchemy import create_engine, func
from sqlalchemy.orm import sessionmaker

engine = create_engine('sqlite:///pingouin.db')
Base.metadata.bind = engine
Base.metadata.create_all(engine)

DBSession = sessionmaker(bind=engine)
session = DBSession()

total = session.query(Pingouin).count()
nb_par_espece = session.query(Pingouin.espece, func.count(Pingouin.id).label('total')).group_by(Pingouin.espece).all()
nb_especes = session.query(Pingouin.espece).distinct().count()
nb_par_ile = session.query(Pingouin.ile, func.count(Pingouin.id).label('total')).group_by(Pingouin.ile).all()
nb_iles = session.query(Pingouin.ile).distinct().count()
longueur_moyenne_bec = session.query(func.avg(Pingouin.longueur_bec)).scalar()
max_prof_bec = session.query(func.max(Pingouin.profondeur_bec)).scalar()
nb_par_sexe = session.query(Pingouin.sex, func.count(Pingouin.id).label('total')).group_by(Pingouin.sex).all()
min_age = session.query(func.extract('year', func.now()) - func.max(Pingouin.annee_naissance)).scalar()
max_age = session.query(func.extract('year', func.now()) - func.min(Pingouin.annee_naissance)).scalar()

print('1 - Combien il y a-t-il de pingouins au total ?')
print(total)
print('2 - Pour chaque espèce, combien il y a-t-il d’individus ?')
print('\n'.join([f'{p.espece} : {p.total} individus' for p in nb_par_espece]))
print('3 - Combien il y a-t-il d’espèces ?')
print(nb_especes)
print('4 - Pour chaque île, combien il y a-t-il d’individus ?')
print('\n'.join([f'{p.ile} : {p.total} individus' for p in nb_par_ile]))
print('5 - Combien il y a-t-il d’iles ?')
print(nb_iles)
print('6 - Longueur moyenne des becs')
print(f'{round(longueur_moyenne_bec, 2)} cm')
print('7 - Quelle est la plus grande profondeur de bec ?')
print(f'{max_prof_bec} cm')
print('8 - Combien il y a-t-il de pingouins pour chaque sexe ?')
print('\n'.join([f'{p.sex} : {p.total} individus' for p in nb_par_sexe]))
print('9 - Quel est l’âge du plus jeune pingouin ?')
print(f'{min_age} ans')
print('10 - Quel est l’âge du pingouin le plus âgé ?')
print(f'{max_age} ans')