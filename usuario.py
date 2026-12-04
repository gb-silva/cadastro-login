from instancia_banco import db

# atributos: idUsuario, nomeUsuario, emailUsuario, senhaUsuario, telefoneUsuario, cpfUsuario

class Usuario(db.Model):
    idUsuario = db.Column(db.Integer, primary_key=True)
    nomeUsuario = db.Column(db.String(200), nullable=False)
    emailUsuario = db.Column(db.String(300), nullable=False)
    senhaUsuario = db.Column(db.String(162), nullable=False)
    telefoneUsuario = db.Column(db.String(300), nullable=False)
    cpfUsuario = db.Column(db.String(300), nullable=False)
    emailHmac = db.Column(db.String(200), nullable=False)