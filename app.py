from flask import Flask, render_template, request, redirect, url_for, session, jsonify
import random
import sqlite3
from datetime import datetime
import os

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'bingo_secret_key_2024_mude_em_producao')

# Definir caminho do banco de dados (funciona em produção e desenvolvimento)
# Em produção, usar diretório temporário ou persistente conforme o serviço
DATABASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'bingo.db')

def init_db():
    """Inicializa o banco de dados"""
    try:
        conn = sqlite3.connect(DATABASE)
        c = conn.cursor()
        
        # Tabela de participantes
        c.execute('''CREATE TABLE IF NOT EXISTS participantes
                     (id INTEGER PRIMARY KEY AUTOINCREMENT,
                      nome TEXT NOT NULL,
                      email TEXT,
                      cartela TEXT,
                      data_cadastro TIMESTAMP DEFAULT CURRENT_TIMESTAMP)''')
        
        # Tabela de números sorteados
        c.execute('''CREATE TABLE IF NOT EXISTS numeros_sorteados
                     (id INTEGER PRIMARY KEY AUTOINCREMENT,
                      numero INTEGER NOT NULL,
                      data_sorteio TIMESTAMP DEFAULT CURRENT_TIMESTAMP)''')
        
        conn.commit()
        conn.close()
        print(f'✅ Banco de dados inicializado: {DATABASE}')
    except Exception as e:
        print(f'⚠️ Erro ao inicializar banco de dados: {e}')

def get_db():
    """Obtém conexão com o banco de dados"""
    # Garantir que as tabelas existam a cada conexão (seguro e idempotente)
    init_db()
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def gerar_cartela():
    """Gera uma cartela de bingo única (5x5)"""
    cartela = []
    numeros_usados = set()
    
    # B: 1-15, I: 16-30, N: 31-45, G: 46-60, O: 61-75
    ranges = {
        'B': (1, 15),
        'I': (16, 30),
        'N': (31, 45),
        'G': (46, 60),
        'O': (61, 75)
    }
    
    colunas = ['B', 'I', 'N', 'G', 'O']
    
    for col in colunas:
        coluna_numeros = []
        min_val, max_val = ranges[col]
        
        # Gerar 5 números únicos para cada coluna
        while len(coluna_numeros) < 5:
            num = random.randint(min_val, max_val)
            if num not in numeros_usados:
                coluna_numeros.append(num)
                numeros_usados.add(num)
        
        coluna_numeros.sort()
        cartela.append(coluna_numeros)
    
    # O centro (N, linha 3) é sempre livre
    cartela[2][2] = 'FREE'
    
    return cartela

@app.route('/')
def index():
    """Página inicial"""
    return render_template('index.html')

@app.route('/health')
def health():
    """Rota de verificação de saúde (para debug)"""
    try:
        conn = get_db()
        c = conn.cursor()
        
        # Verificar se as tabelas existem
        c.execute("SELECT name FROM sqlite_master WHERE type='table'")
        tabelas = [row[0] for row in c.fetchall()]
        
        # Contar registros
        c.execute('SELECT COUNT(*) FROM participantes')
        total_participantes = c.fetchone()[0]
        
        c.execute('SELECT COUNT(*) FROM numeros_sorteados')
        total_numeros = c.fetchone()[0]
        
        conn.close()
        
        return jsonify({
            'status': 'ok',
            'database': DATABASE,
            'tabelas': tabelas,
            'total_participantes': total_participantes,
            'total_numeros_sorteados': total_numeros
        })
    except Exception as e:
        return jsonify({
            'status': 'erro',
            'erro': str(e),
            'database': DATABASE
        }), 500

@app.route('/cadastro', methods=['GET', 'POST'])
def cadastro():
    """Cadastro de participantes"""
    if request.method == 'POST':
        nome = request.form.get('nome', '').strip()
        email = request.form.get('email', '').strip()
        
        if not nome:
            return render_template('cadastro.html', erro='Nome é obrigatório!')
        
        # Gerar cartela única
        cartela = gerar_cartela()
        cartela_str = str(cartela)
        
        # Salvar no banco
        conn = get_db()
        c = conn.cursor()
        c.execute('INSERT INTO participantes (nome, email, cartela) VALUES (?, ?, ?)',
                  (nome, email, cartela_str))
        participante_id = c.lastrowid
        conn.commit()
        conn.close()
        
        # Salvar na sessão
        session['participante_id'] = participante_id
        session['nome'] = nome
        session['cartela'] = cartela
        
        return redirect(url_for('minha_cartela'))
    
    return render_template('cadastro.html')

@app.route('/minha_cartela')
def minha_cartela():
    """Exibe a cartela do participante"""
    if 'participante_id' not in session:
        return redirect(url_for('cadastro'))
    
    # Buscar números sorteados
    conn = get_db()
    c = conn.cursor()
    c.execute('SELECT numero FROM numeros_sorteados ORDER BY data_sorteio')
    numeros_sorteados = [row[0] for row in c.fetchall()]
    conn.close()
    
    cartela = session.get('cartela', [])
    nome = session.get('nome', 'Participante')
    
    return render_template('minha_cartela.html', 
                         cartela=cartela, 
                         nome=nome,
                         numeros_sorteados=numeros_sorteados)

@app.route('/admin')
def admin():
    """Painel do administrador"""
    # Verificar se é admin (em produção, usar autenticação adequada)
    admin_key = request.args.get('key', '')
    expected_key = os.environ.get('ADMIN_KEY', 'admin123')  # Mude em produção!
    if admin_key != expected_key:
        return render_template('admin_login.html')
    
    # Buscar estatísticas
    conn = get_db()
    c = conn.cursor()
    
    c.execute('SELECT COUNT(*) FROM participantes')
    total_participantes = c.fetchone()[0]
    
    c.execute('SELECT numero FROM numeros_sorteados ORDER BY data_sorteio')
    numeros_sorteados = [row[0] for row in c.fetchall()]
    
    conn.close()
    
    return render_template('admin.html', 
                         total_participantes=total_participantes,
                         numeros_sorteados=numeros_sorteados)

@app.route('/api/sortear_numero', methods=['POST'])
def sortear_numero():
    """API para sortear um número"""
    admin_key = request.json.get('key', '')
    expected_key = os.environ.get('ADMIN_KEY', 'admin123')
    if admin_key != expected_key:
        return jsonify({'erro': 'Não autorizado'}), 401
    
    # Buscar números já sorteados
    conn = get_db()
    c = conn.cursor()
    c.execute('SELECT numero FROM numeros_sorteados')
    numeros_sorteados = [row[0] for row in c.fetchall()]
    
    # Números possíveis: 1-75
    numeros_disponiveis = [n for n in range(1, 76) if n not in numeros_sorteados]
    
    if not numeros_disponiveis:
        return jsonify({'erro': 'Todos os números já foram sorteados!'}), 400
    
    # Sortear número
    numero_sorteado = random.choice(numeros_disponiveis)
    
    # Salvar no banco
    c.execute('INSERT INTO numeros_sorteados (numero) VALUES (?)', (numero_sorteado,))
    conn.commit()
    conn.close()
    
    return jsonify({
        'numero': numero_sorteado,
        'total_sorteados': len(numeros_sorteados) + 1
    })

@app.route('/api/numeros_sorteados', methods=['GET'])
def api_numeros_sorteados():
    """API para obter números sorteados"""
    conn = get_db()
    c = conn.cursor()
    c.execute('SELECT numero FROM numeros_sorteados ORDER BY data_sorteio')
    numeros = [row[0] for row in c.fetchall()]
    conn.close()
    
    return jsonify({'numeros': numeros})

@app.route('/api/resetar', methods=['POST'])
def resetar():
    """API para resetar o jogo"""
    admin_key = request.json.get('key', '')
    expected_key = os.environ.get('ADMIN_KEY', 'admin123')
    if admin_key != expected_key:
        return jsonify({'erro': 'Não autorizado'}), 401
    
    conn = get_db()
    c = conn.cursor()
    c.execute('DELETE FROM numeros_sorteados')
    conn.commit()
    conn.close()
    
    return jsonify({'sucesso': True})

# Inicializar banco de dados quando o módulo for importado
# Isso garante que as tabelas sejam criadas mesmo em produção (gunicorn, etc)
init_db()

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    debug = os.environ.get('FLASK_DEBUG', 'False').lower() == 'true'
    app.run(debug=debug, host='0.0.0.0', port=port)

