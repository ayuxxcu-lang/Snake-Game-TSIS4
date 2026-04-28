import psycopg2
from config import DB_CONFIG # config.py файлынан баптауларды алу

def get_db_connection():
    """ Базаға қосылу орнату функциясы """
    return psycopg2.connect(**DB_CONFIG)

def get_or_create_player(username):
    """ Ойыншыны базаға тіркеу немесе ID-ін алу """
    conn = get_db_connection()
    cur = conn.cursor()
    # Егер ойыншы бұрын болса, қайта қоспайды
    cur.execute("INSERT INTO players (username) VALUES (%s) ON CONFLICT (username) DO NOTHING;", (username,))
    cur.execute("SELECT id FROM players WHERE username = %s;", (username,))
    player_id = cur.fetchone()[0]
    conn.commit()
    cur.close()
    conn.close()
    return player_id

def save_game_result(player_id, score, level):
    """ Ойын нәтижесін базаға сақтау """
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("INSERT INTO game_sessions (player_id, score, level_reached) VALUES (%s, %s, %s);",
                (player_id, score, level))
    conn.commit()
    cur.close()
    conn.close()

def get_personal_best(player_id):
    """ Ойыншының ең жоғарғы рекордын алу """
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT MAX(score) FROM game_sessions WHERE player_id = %s;", (player_id,))
    res = cur.fetchone()[0]
    cur.close()
    conn.close()
    return res if res else 0