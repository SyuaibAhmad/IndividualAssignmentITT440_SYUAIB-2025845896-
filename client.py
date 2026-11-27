
import socket

SERVER_IP = "127.0.0.1"
SERVER_PORT = 17

def start_client():

	client_socket = socket.socket(
		socket.AF_INET,
		socket.SOCK_STREAM
	)

	try:
		client_socket.connect(
			(SERVER_IP, SERVER_PORT)
	)

		print("Connected to QOTD server!")
		print("Receiving quote...\n")

		data = b""

		while True:
			part = client_socket.recv(1024)

			if not part:
				break

			data += part

		quote = data.decode("utf-8")

		print("Quote of the day: ")
		print("------------------")
		print(quote)

	except ConnectionRefusedError:
		print("Connection failed.")
		print("Please check whether the server is running.")

	except Exception as error:
		print(f"Error: {error}")

	finally:
		client_socket.close()

if __name__ == "__main__":
	start_client()
