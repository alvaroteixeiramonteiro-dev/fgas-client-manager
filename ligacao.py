import mysql.connector as ligar
from mysql.connector import Error

def conectar():
    try:
        conn = ligar.connect(host="localhost", user="root",
                            password="", database="turma35")
        return conn
    except Error as erro:
        print(f"Erro ao ligar à base de dados: {erro}")
        return False