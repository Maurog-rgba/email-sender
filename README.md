# scripts

# Python

## 1. Criando um Ambiente Virtual

Antes de instalar dependências, crie um ambiente virtual para isolar pacotes do seu projeto.

### **Criar o ambiente virtual:**

```bash
python -m venv venv
```

### **Ativar o ambiente virtual:**

* **Windows** :

```bash
  venv\Scripts\activate
```

* **Linux/macOS** :

```bash
  source venv/bin/activate
```

---

## 2. Instalando Dependências

Caso tenha um arquivo `requirements.txt` com as dependências do projeto, instale-as com:

```bash
pip install -r requirements.txt
```

Caso precise gerar um novo `requirements.txt`, use:

```bash
pip freeze > requirements.txt
```

---

3. Desativando o Ambiente Virtual

Para desativar o ambiente virtual:

```bash
deactivate
```
