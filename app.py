""" App """
from flask import Flask, jsonify, request
from models.refeicao import Refeicao
from database import db


app = Flask(__name__)
app.config['SECRET_KEY'] = "ultrasecret"
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'

db.init_app(app)


@app.route('/refeicao', methods=['POST'])
def criar_refeicao():
    """ criar refeicao """
    data = request.json

    if data.get('nome'):
        refeicao = Refeicao(
            nome=data.get('nome'),
            descricao=data.get('descricao'),
            data_hora=data.get('data_hora'),
            na_dieta=data.get('na_dieta')
        )
        db.session.add(refeicao)
        db.session.commit()
        return jsonify({"message": "Refeição registrada com sucesso"})

    return jsonify({"message": "Entrada inválida!"}), 400


if __name__ == "__main__":
    app.run(debug=True)
