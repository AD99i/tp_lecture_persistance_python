from sqlalchemy import Column, Integer, Float, String
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class Pingouin(Base):
    __tablename__ = 'pingouin'

    id = Column(Integer, primary_key=True)
    espece = Column(String(20), nullable=False)
    ile = Column(String(20), nullable=False)
    longueur_bec = Column(Float)
    profondeur_bec = Column(Float)
    longueur_nageoire = Column(Float)
    poids = Column(Float)
    sex = Column(String(6))
    annee_naissance = Column(Integer)