from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return '''
    <html>
        <head>
            <title>Flask App</title>
        </head>
        <body>
            <h1>Hello World!(H1)</h1>
            <p>This app is deployed using Render.(Paragraph)</p>
            <img src="/static/image.jpg" width="300">
        </body>
    </html>
    '''

if __name__ == '__main__':
    app.run()