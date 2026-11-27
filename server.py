import socket
import random
import threading

HOST = "0.0.0.0"
PORT = 17

quotes = [
	"Success is a small effort repeated everyday.",
	"The secret of getting ahead is getting started.",
	"Believe that you can and its possible.",
	"Great things are not happening overnight but it is a continuous process of effort."
]

def handle_client(client_socket, client_address):
	print(f"Client connected: {client_address}")

	try:
		quote = random.choice(quotes)

		message = (quote + "\r\n").encode("utf-8")

		client_socket.sendall(message)

		print(f"Quote sent to {client_address}: {quote}")

	except Exception as error:
		print(f"Error: {error}")

	finally:
		client_socket.close()
		print(f"Connection closed: {client_address}")

def start_server():

	server_socket = socket.socket(
		socket.AF_INET,
		socket.SOCK_STREAM
	)

	server_socket.setsockopt(
		socket.SOL_SOCKET,
		socket.SO_REUSEADDR,
		1
	)

	server_socket.bind((HOST, PORT))

	server_socket.listen()

	print(f"QOTD server running on port {PORT}")
	print("Waiting for clients...")

	while True:
		client_socket, client_address = server_socket.accept()

		thread = threading.Thread(
			target = handle_client,
			args = (client_socket, client_address)
		)

		thread.start()

if __name__ == "__main__":
	start_server()






















