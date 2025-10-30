import socket
import threading

# Konfigurasi koneksi ke server
HOST = '127.0.0.1'
PORT = 55555

nickname = input("Enter your nickname: ")

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

# Fungsi untuk menerima pesan dari server (looping)
def receive_messages():
    while True:
        try:
            message = client.recv(1024).decode('utf-8')
            if message == 'NICK':
                client.send(nickname.encode('utf-8'))
            else:
                print(message)
        except:
            print("[ERROR] Connection closed.")
            client.close()
            break

# Fungsi untuk mengirim pesan ke server (looping)
def send_messages():
    while True:
        try:
            message = f'{nickname}: {input("")}'
            client.send(message.encode('utf-8'))
        except:
            print("[ERROR] Failed to send message.")
            client.close()
            break

# Jalankan dua thread: menerima dan mengirim pesan
receive_thread = threading.Thread(target=receive_messages)
receive_thread.start()

write_thread = threading.Thread(target=send_messages)
write_thread.start()