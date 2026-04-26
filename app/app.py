from flask import Flask
import redis
import os

app = Flask(__name__)

# Koneksi ke Redis menggunakan nama service di docker-compose
cache = redis.Redis(host='redis', port=6379)

def get_hit_count():
    return cache.incr('hits')

@app.route('/')
def hello():
    count = get_hit_count()
    return f'Halo! Pesan ini dari Flask. Halaman ini sudah dilihat {count} kali.\n'

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
