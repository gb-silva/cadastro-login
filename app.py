import base64
import hashlib
import hmac
import os
from dotenv import load_dotenv
from flask import Flask, redirect, render_template, request, session, url_for
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import check_password_hash, generate_password_hash
from cryptography.hazmat.primitives.ciphers.aead import AESGCM # AES modo GCM para autenticação, integridade e confidencialidade de dados
from instancia_banco import db
from usuario import Usuario

load_dotenv()

# Inicializando as variáveis de ambiente
aes_key = os.getenv('CRYPTOGRAPHY_AES_KEY')
database_pass = os.getenv('DATABASE_PASSWORD')
flask_session_key = os.getenv('FLASK_SESSION_KEY')
hmac_pass_key = os.getenv('HMAC_KEY')

aesgcm = AESGCM(base64.b64decode(aes_key))

app = Flask(__name__)
app.secret_key = flask_session_key

# Formato: postgresql+psycopg://usuario:senha@host:porta/nome_do_banco
app.config["SQLALCHEMY_DATABASE_URI"] = f"postgresql+psycopg://postgres:{database_pass}@localhost:5432/cadastro-exemplo"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

with app.app_context():
    db.create_all()

@app.route('/')
def home_page():
    return '<h1>Hello World</h1>'

@app.route('/criar')
def create_page():
    return render_template('signup.html')

@app.route('/validar', methods=['POST'])
def validar_page():
    if request.method == 'POST':
        nome_usuario = request.form.get('nome')
        email_usuario = request.form.get('email')
        senha_usuario = request.form.get('senha')
        telefone_usuario = request.form.get('telefone')
        cpf_usuario = request.form.get('cpf')

        # Criptografia de dados sensíveis utilizando AES-GCM

        email_nonce = os.urandom(12) # Gera o nonce/valor único que será utilizado nos cálculos matemáticos por trás do algoritmo
        telefone_nonce = os.urandom(12)
        cpf_nonce = os.urandom(12)

        email_criptografado = aesgcm.encrypt(email_nonce, email_usuario.encode(), None) # gera o texto cifrado
        telefone_criptografado = aesgcm.encrypt(telefone_nonce, telefone_usuario.encode(), None)
        cpf_criptografado = aesgcm.encrypt(cpf_nonce, cpf_usuario.encode(), None)

        # Forma correta de armazenar uma senha no Banco de Dados

        hash_senha = generate_password_hash(senha_usuario)

        # e ai inserir o hash da senha no banco de dados
        # na hora em que for efetuar o login, gerar o hash do que o usuário escreveu e comparar com o hash armazenado

        # Gerar hash do email com HMAC (usado para autenticação, combinado com o algoritmo sha-256)

        hash_email = hmac.new(hmac_pass_key.encode(), email_usuario.encode(), hashlib.sha256).hexdigest() # retorna uma string do objeto hmac

        # Finalmente, hora de criar um usuário e salvar ele no Banco

        novo_usuario = Usuario(nomeUsuario=nome_usuario, emailUsuario=email_criptografado+email_nonce, senhaUsuario=hash_senha, telefoneUsuario=telefone_criptografado+telefone_nonce, cpfUsuario=cpf_criptografado+cpf_nonce, emailHmac=hash_email)

        db.session.add(novo_usuario)
        db.session.commit()
        
        # só salvo os dados em uma session (que é tipo um cookie) depois do commit, pois as alterações foram devidamente registradas no banco

        session['id'] = novo_usuario.idUsuario

    return redirect(url_for('create_page'))

@app.route('/login')
def login_page():
    return render_template('signin.html')

@app.route('/fazerlogin', methods=['GET', 'POST'])
def efetuar_login():
    if request.method == 'POST':
        email = request.form.get('email')
        senha = request.form.get('senha')

        hash_email = hmac.new(hmac_pass_key.encode(), email.encode(), hashlib.sha256).hexdigest()

        id_usuario = session.get('id')

        stmt = db.select(Usuario).where(Usuario.idUsuario == id_usuario)
        query_usuario = db.session.execute(stmt).scalar_one_or_none()

        if query_usuario:
            if check_password_hash(query_usuario.senhaUsuario, senha) and hash_email == query_usuario.emailHmac:
                print("Senhas iguais. Válido!")
                return redirect(url_for('inicio_page'))
            else:
                print(False)
                return redirect(url_for('efetuar_login'))

@app.route('/inicio')
def inicio_page():
    id_usuario = session.get('id')

    stmt = db.select(Usuario).where(Usuario.idUsuario == id_usuario)
    usuario = db.session.execute(stmt).scalar_one_or_none()

    return render_template('inicio.html', usuario=usuario)

@app.route('/excluir')
def excluir_perfil():
    id_usuario = session.get('id')
    
    stmt = db.select(Usuario).where(Usuario.idUsuario == id_usuario)
    usuario = db.session.execute(stmt).scalar_one_or_none()

    try:
        if usuario:
            db.session.delete(usuario)
            db.session.commit()
    except Exception:
        print("Houve algum problema")

    return render_template('excluir.html')

@app.route('/inserir')
def inserir_usuario():
    ...

if __name__ == '__main__':
    app.run(debug=True)