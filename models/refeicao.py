""" refeicao model """
from database import db


class Refeicao(db.Model):
    """ Refeição model """
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(64), nullable=False)
    descricao = db.Column(db.String(128))
    data_hora = db.Column(db.String(64))
    na_dieta = db.Column(db.Boolean)
