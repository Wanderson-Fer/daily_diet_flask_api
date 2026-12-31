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


@app.route('/refeicao/<int:refeicao_id>', methods=['GET'])
def obter_refeicao(refeicao_id):
    """ obtem refeicao especifica """
    refeicao = Refeicao.query.get(refeicao_id)

    if refeicao:
        return jsonify({
            "refeicao": refeicao.nome,
            "descricao": refeicao.descricao,
            "data_hora": refeicao.data_hora,
            "na_dieta": 'sim' if refeicao.na_dieta else 'não'
        })

    return jsonify({"message": "Refeição não encontrada!"}), 404


@app.route('/refeicao/<int:refeicao_id>', methods=['PUT'])
def editar_refeicao(refeicao_id):
    """ edita refeicao especifica """
    refeicao = Refeicao.query.get(refeicao_id)
    data = request.json

    if refeicao and data.get("nome"):
        refeicao.nome = data.get("nome")
        refeicao.descricao = data.get("descricao", refeicao.descricao)
        refeicao.data_hora = data.get("data_hora", refeicao.data_hora)
        refeicao.na_dieta = data.get("na_dieta", refeicao.na_dieta)

        db.session.commit()

        return jsonify({"message": "Refeição alterada com sucesso!"})

    return jsonify({"message": "Refeição não encontrada!"}), 404


@app.route('/refeicao/<int:refeicao_id>', methods=['DELETE'])
def deletar_refeicao(refeicao_id):
    """ deleta refeicao especifica """
    refeicao = Refeicao.query.get(refeicao_id)

    if refeicao:
        db.session.delete(refeicao)
        db.session.commit()

        return jsonify({"message": "Refeição deletada com sucesso!"})

    return jsonify({"message": "Refeição não encontrada!"}), 404


@app.route('/refeicoes', methods=['GET'])
def visualizar_refeicoes():
    """ visualizar refeicoes """
    refeicoes = []

    for refeicao in Refeicao.query.all():
        refeicoes.append({
            "refeicao": refeicao.nome,
            "descricao": refeicao.descricao,
            "data_hora": refeicao.data_hora,
            "na_dieta": 'sim' if refeicao.na_dieta else 'não'
        })

    return jsonify(refeicoes)


if __name__ == "__main__":
    app.run(debug=True)
