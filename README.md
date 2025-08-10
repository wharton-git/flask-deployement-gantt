# Installation (*in terminal*)

___

> *Note* : Make sure you have Python installed

1. Enter into backend folder
```bash
cd backend
```

2. Create a python virtual environment (you can skip it if you have already create virtual environment)
```bash
python -m venv .env
```

3. Activate it (make sure the virtual environment name is correct)

***On Windows***
```bash
.\.env\Scripts\activate
```
***On Linux***
```bash
source ./.env/bin/activate
```

4. Once virtual environment is activated, install dependencies (you can skip if you have already installed all necessary dependencies)
```bash
pip install flask flask-CORS
```

5. Run the flask server
```bash
flask run
```


