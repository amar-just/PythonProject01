import configparser

config = configparser.RawConfigParser()
config.read(r'C:\Users\Admin\PycharmProjects\PythonProject01\config.ini')

class ReadValues:

    @staticmethod
    def geturl():
        url = config.get('login data', 'url')
        return url

    @staticmethod
    def getusername():
        username = config.get('login data', 'username')
        return username

    @staticmethod
    def getpassword():
        password = config.get('login data', 'password')
        return password




