from flask import Flask, render_template, request
from password_generator import to_generated_password 

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    generated_password = ""
    error_message = ""
    if request.method == 'POST':
        try:
            
            size_str = request.form.get('password_size')
            if size_str:
                password_size = int(size_str)
                if password_size <= 0:
                    error_message = "O tamanho da senha deve ser um número positivo."
                else:
                    generated_password = to_generated_password(password_size)
            else:
                error_message = "Por favor, insira um tamanho para a senha."
        except ValueError:
            error_message = "Tamanho inválido. Por favor, insira um número inteiro."
        except Exception as e:
            error_message = f"Ocorreu um erro inesperado: {e}"

    return render_template('index.html', 
                           generated_password=generated_password,
                           error_message=error_message)

if __name__ == '__main__':
    app.run(debug=True) 
