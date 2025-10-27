from assets.modules.windows import *
import socket, time, threading, pickle

class Client(socket.socket):
    
    def __init__(self, PORT, SERVER):

        super().__init__(socket.AF_INET, socket.SOCK_STREAM)

        self.HEADER = 64
        self.SERVER = SERVER
        self.PORT = PORT
        self.FORMAT = 'utf-8'

        self.window = None
        self.friend_list = None
        self.username = ""
        self.sending = False
        
    
    def attempt_connect(self):
        try:
            self.connect((self.SERVER, self.PORT))
            return True
        except:
            return False

    def set_window(self, window):
        match window:
            case "LOGIN":
                self.window = Login_Window(self)
            case "OFFLINE":
                self.window = Offline_Window(self)
            case "MAIN":
                self.window = Message_Window(self)
                thread = threading.Thread(target=self.update_message_window)
                thread.start()

    def set_username(self, username):
        self.username = username

    def get_username(self):
        return self.username

    def post(self, action, data):

        if self.sending is True:
            return False
        
        self.sending = True

        message = {"action": action, "arguments": data}

        message = pickle.dumps(message)
        msg_length = len(message)
        send_length = str(msg_length).encode(self.FORMAT)
        send_length += b' ' * (self.HEADER - len(send_length))
        self.send(send_length)
        self.send(message)
        
        tweet = self.recv(2048)
        tweet = pickle.loads(tweet)

        self.sending = False

        return tweet

    def update_message_window(self):
        loop = True
        while loop:
            time.sleep(1)
            loop = self.window.update_thread(self)
