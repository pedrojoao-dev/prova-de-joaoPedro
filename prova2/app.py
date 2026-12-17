from flask import Flask, render_template, request

from dados import oficinas
from processamento import filtrar_oficinas, validar_grupo
# 3. Importe aqui as duas funções de processamento.py.

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def consultar():
    if request.method == "GET":
        return render_template("oficinas.html")

    texto = request.form.get("pessoas", "")
    oficina  = None
    erro = None

    grupo_validar = validar_grupo(texto)
    if grupo_validar[0] == None:
        erro = grupo_validar[1]
        return render_template("oficinas.html", pendente = False, resultado = oficina, erro = erro)
    
    num_grupo = grupo_validar[0]
    oficina = filtrar_oficinas(oficinas, num_grupo)

    return render_template("oficinas.html", pendente = False, resultado = oficina, erro = erro)


if __name__ == "__main__":
    app.run()
