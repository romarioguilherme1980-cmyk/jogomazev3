from flask import Flask
import webbrowser

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>Meu site está rodando! 🚀</h1>
    <p>Se você está vendo isso, deu certo.</p>
    """

if __name__ == "__main__":
    url = "http://127.0.0.1:5000"
    webbrowser.open(url)
    app.run()