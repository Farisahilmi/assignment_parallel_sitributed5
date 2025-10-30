import socket
import threading

# Konfigurasi server
HOST = '127.0.0.1'  # localhost
PORT = 55555        # port bebas

# Menyimpan client dan nickname
clients = []
nicknames = []

# Fungsi broadcast: mengirim pesan ke semua client
def broadcast(message):
    for client in clients:
        try:
            client.send(message)
        except:
            clients.remove(client)

# Fungsi untuk menangani komunikasi dengan setiap client
def handle_client(client):
    while True:
        try:
            message = client.recv(1024)
            broadcast(message)
        except:
            index = clients.index(client)
            clients.remove(client)
            client.close()
            nickname = nicknames[index]
            broadcast(f"{nickname} left the chat.".encode('utf-8'))
            nicknames.remove(nickname)
            break

# Fungsi utama untuk menerima koneksi baru
def receive_connections():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((HOST, PORT))
    server.listen()

    print(f"[SERVER] Running on {HOST}:{PORT}")
    print("[SERVER] Waiting for connections...")

    while True:
        client, address = server.accept()
        print(f"[NEW CONNECTION] {address} connected")

        client.send("NICK".encode('utf-8'))
        nickname = client.recv(1024).decode('utf-8')
        nicknames.append(nickname)
        clients.append(client)

        print(f"Nickname of client: {nickname}")
        broadcast(f"{nickname} joined the chat!".encode('utf-8'))
        client.send("Connected to the server!".encode('utf-8'))

        # Thread baru untuk setiap client
        thread = threading.Thread(target=handle_client, args=(client,))
        thread.start()

# Jalankan server
receive_connections()