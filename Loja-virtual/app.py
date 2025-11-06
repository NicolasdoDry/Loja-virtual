# Importa as funções necessárias do Flask
from flask import Flask, render_template, request, redirect, url_for

# Importando a biblioteca do MySQL
import mysql.connector

# Cria a aplicação Flask
app = Flask(__name__)

# -----------------------------------------------------------
# Configurando a conexão com o banco de dados MySQL
# -----------------------------------------------------------
def get_connection():
    return mysql.connector.connect(
        host="localhost",       # endereço do servidor MySQL
        port=3306,              # porta padrão do MySQL
        user="root",            # troque pelo seu usuário
        password="senai",       # troque pela sua senha
        database="bdprodutos"   # nome do seu banco de dados
    )

# -----------------------------------------------------------
# ROTAS DA NOSSA APLICAÇÃO
# -----------------------------------------------------------

# -----------------------------------------------------------
# ROTA DE PRODUTOS
# -----------------------------------------------------------
@app.route('/produtos/cadastrar', methods=["GET", "POST"])
def cadastrarProduto():
    if request.method == "POST":
        nome = request.form["nome"]
        descricao = request.form["descricao"]
        preco = request.form["preco"]
        fabricante = request.form["fabricante"]

        try:
            conn = get_connection()
            cursor = conn.cursor()

            sql = """
                INSERT INTO tbprodutos (NOME, DESCRICAO, PRECO, FABRICANTE)
                VALUES (%s, %s, %s, %s)
            """

            valores = (nome, descricao, preco, fabricante)
            cursor.execute(sql, valores)
            conn.commit()
            conn.close()

            return redirect(url_for("cadastrarProduto"))

        except Exception as e:
            return f"Erro ao cadastrar produto: {e}"

    # Se for GET, apenas exibe o formulário
    return render_template("produtos/cadastrar.html")

# -----------------------------------------------------------
# Executa a aplicação Flask
# -----------------------------------------------------------
if __name__ == "__main__":
    app.run(debug=True)
