from flask import Flask, jsonify, request
import psycopg2
import os

app = Flask(__name__)

# --------------------------------------------
# CONFIG POSTGRES
# --------------------------------------------

DB_HOST = "database-1.coeaxlbz9y36.us-east-1.rds.amazonaws.com"
DB_NAME = "ecommerce"
DB_USER = "cubone27"
DB_PASSWORD = "cubone27"

# --------------------------------------------
# CONEXION
# --------------------------------------------

def get_connection():
    return psycopg2.connect(
        host=DB_HOST,
        database=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD
    )

# --------------------------------------------
# ENDPOINT 1
# /pages/top
# --------------------------------------------
@app.route("/pages/top")
def top_pages():

    metric = request.args.get("metric")
    limit = request.args.get("limit", 10)

    conn = get_connection()
    cur = conn.cursor()

    if metric == "time_on_page":

        query = f"""
        SELECT page_url, avg_time
        FROM top_pages
        ORDER BY avg_time DESC
        LIMIT {limit}
        """

        cur.execute(query)

        rows = cur.fetchall()

        result = []

        for row in rows:
            result.append({
                "page_url": row[0],
                "avg_time": float(row[1])
            })

    else:

        query = f"""
        SELECT page_type, bounce_sessions
        FROM bounce_rate
        ORDER BY bounce_sessions DESC
        LIMIT {limit}
        """

        cur.execute(query)

        rows = cur.fetchall()

        result = []

        for row in rows:
            result.append({
                "page_type": row[0],
                "bounce_sessions": int(row[1])
            })

    cur.close()
    conn.close()

    return jsonify(result)
# --------------------------------------------
# ENDPOINT 2
# /sessions/summary
# --------------------------------------------

@app.route("/sessions/summary")
def sessions_summary():

    country = request.args.get("country")

    conn = get_connection()
    cur = conn.cursor()

    query = f"""
    SELECT COUNT(*)
    FROM top_pages
    """

    cur.execute(query)

    total = cur.fetchone()

    cur.close()
    conn.close()

    return jsonify({
        "country": country,
        "total_sessions": total[0]
    })

# --------------------------------------------
# ENDPOINT 3
# /anomalies
# --------------------------------------------

@app.route("/anomalies")
def anomalies():

    conn = get_connection()
    cur = conn.cursor()

    query = """
    SELECT *
    FROM anomalies
    LIMIT 100
    """

    cur.execute(query)

    rows = cur.fetchall()

    cur.close()
    conn.close()

    return jsonify(rows)

# --------------------------------------------

@app.route("/")
def home():
    return jsonify({
        "message": "ShopStream Analytics API"
    })
