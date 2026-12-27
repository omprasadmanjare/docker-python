from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():

    return """
    <html>

    <head>
        <title>Python Docker Project</title>
    </head>

    <body style="background-color:lightblue;
                 text-align:center;
                 margin-top:150px;">

        <h1>Welcome to Python Docker Project</h1>

        <h2>Version 1</h2>

        <h3>Deployed using Jenkins and Docker</h3>

        <p>Python + Flask + GitHub + Jenkins</p>

    </body>

    </html>
    """


if __name__ == "__main__":

    app.run(host="0.0.0.0", port=5000)
