from fastapi import HTTPException, FastAPI
from database import connectionSetup

app = FastAPI(title="Crypto Price Tracker API")

@app.get("/")
def home():
    return {"message": "Welcome to the Crypto Tracking API. Go to /docs to test it out!"}

@app.get('/crypto')
def get_all_prices():
    try:
        cursor, connection = connectionSetup()
        cursor.execute("SELECT coin, price, timestamp FROM crypto_prices ORDER BY timestamp DESC;")
        rows = cursor.fetchall()
        cursor.close()
        connection.close()
        return {"data": [{"coin": r[0], "price": float(r[1]), "time": r[2]} for r in rows]}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get('/crypto/max')
def get_max_prices():
    try:
        cursor, connection = connectionSetup()
        cursor.execute("SELECT coin, MAX(price) FROM crypto_prices GROUP BY coin;")
        rows = cursor.fetchall()
        cursor.close()
        connection.close()
        return {"data": [{"coin": r[0], "max_price": float(r[1])} for r in rows]}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get('/crypto/{coin}')
def get_prices_by_coin(coin: str):
    try:
        cursor, connection = connectionSetup()
        cursor.execute("SELECT coin, price, timestamp FROM crypto_prices WHERE coin = %s ORDER BY timestamp DESC;", (coin,))
        rows = cursor.fetchall()
        cursor.close()
        connection.close()
        if not rows:
            raise HTTPException(status_code=404, detail=f"{coin} not found")
        return {"data": [{"coin": r[0], "price": float(r[1]), "time": r[2]} for r in rows]}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get('/crypto/{coin}/latest')
def get_latest_price(coin: str):
    try:
        cursor, connection = connectionSetup()
        cursor.execute("SELECT coin, price, timestamp FROM crypto_prices WHERE coin = %s ORDER BY timestamp DESC LIMIT 1;", (coin,))
        row = cursor.fetchone()
        cursor.close()
        connection.close()
        if not row:
            raise HTTPException(status_code=404, detail=f"{coin} not found")
        return {"coin": row[0], "price": float(row[1]), "time": row[2]}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))