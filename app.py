from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def home():
    return """
    <html lang="de">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>Aegis Security Dashboard</title>
            <style>
                body {
                    margin: 0;
                    background: #080d18;
                    color: white;
                    font-family: Arial, sans-serif;
                    text-align: center;
                    padding: 60px 20px;
                }

                .panel {
                    max-width: 500px;
                    margin: auto;
                    padding: 30px;
                    background: #111b2e;
                    border: 1px solid #1d4e89;
                    border-radius: 16px;
                }

                h1 {
                    color: #3694ff;
                }

                p {
                    color: #b8c7dc;
                }
            </style>
        </head>
        <body>
            <div class="panel">
                <h1>🛡️ AEGIS SECURITY</h1>
                <h2>Dashboard</h2>
                <p>Die Dashboard-Grundlage ist eingerichtet.</p>
                <p>Weitere Funktionen folgen.</p>
            </div>
        </body>
    </html>
    """


@app.route("/api/status")
def status():
    return jsonify({
        "name": "Aegis Security",
        "status": "online"
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)