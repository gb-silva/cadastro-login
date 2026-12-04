# Cadastro e Login com Python

O objetivo foi aplicar, na prática, os meus conhecimentos adquiridos ao longo desse semestre na disciplina de Compliance e Segurança da Informação (além de exercitar, é claro, outras matérias como Banco de Dados I, Desenvolvimento  Web e Linguagens de Programação)

## Tecnologias utilizadas

- **Python:** linguagem utilizada no desenvolvimento da aplicação.
- **Flask:** framework responsável pela estrutura e gerenciamento das rotas da aplicação.
- **Flask-SQLAlchemy / SQLAlchemy:** integração com o banco de dados por meio de ORM (Object-Relational Mapping).
- **Jinja2:** mecanismo de renderização de páginas HTML dinâmicas.
- **HTML5:** estruturação das páginas e formulários.
- **PostgreSQL:** sistema gerenciador de banco de dados.
- **Psycopg:** driver de conexão entre Python e PostgreSQL.

## Funcionalidades

- Cadastro de usuários com nome, e-mail, senha, telefone e CPF.
- Autenticação de usuários por e-mail e senha.
- Gerenciamento de sessões para identificação do usuário autenticado.
- Consulta de informações do usuário cadastrado.
- Exclusão de cadastro.

### Criptografia AES-256-GCM

Utilizei o algoritmo AES para criptografar dados considerados sensíveis, com chave de 256 bits e modo de operação GCM (que fornece confidencialidade, integridade e autenticação dos dados), por meio do módulo `cryptography`.

### Hash de senhas

As senhas não são armazenadas em texto puro nem criptografadas com AES. Para isso, utilizei as funções `generate_password_hash()` e `check_password_hash()` do Werkzeug, responsáveis pela geração e verificação dos hashes.

### HMAC-SHA256

Como o e-mail é armazenado criptografado, implementei também o HMAC (Hash-based Message Authentication Code), utilizando SHA-256.

### Índice Cego (Blind Index)

Implementei um Índice Cego (*Blind Index*) utilizando HMAC-SHA256 para permitir consultas rápidas ao e-mail dos usuários sem precisar descriptografar os registros armazenados no banco de dados.

## Instalação e execução

### 1. Clone o repositório

```bash
git clone https://github.com/gb-silva/cadastro-login.git
```

Entre no diretório do projeto:

```bash
cd cadastro-login
```

### 2. Crie um ambiente virtual

```bash
python -m venv venv
```

Ative o ambiente virtual:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux/macOS:**
```bash
source venv/bin/activate
```

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

### 4. Configure o banco de dados

Crie um banco de dados PostgreSQL chamado `cadastro-exemplo` e configure as credenciais de acesso conforme a configuração da aplicação.

### 5. Configure as variáveis de ambiente

Crie um arquivo `.env` na raiz do projeto e configure as seguintes variáveis:

```env
CRYPTOGRAPHY_AES_KEY=sua_chave_aes_em_base64
DATABASE_PASSWORD=sua_senha_do_postgresql
FLASK_SESSION_KEY=sua_chave_de_sessao
HMAC_KEY=sua_chave_hmac
```

As chaves criptográficas devem ser geradas e mantidas em segurança. Não compartilhe o arquivo `.env` nem envie suas credenciais para o repositório.

### 6. Execute a aplicação

```bash
python app.py
```

## Licença

Este projeto está disponibilizado sob a licença MIT. Consulte o arquivo [LICENSE](LICENSE) para obter mais informações.
