## setup

#### 1. clone the repo

#### 2. install virtual env in your device <if not installed>
##### pip install venv

#### 3. create a virtual env in your device
##### py -m venv .venv **or** python3 -m venv .venv

#### 4. activtes the venv 
- in windows
##### .venv\Scripts\Activate.ps1
- in mac/linux
##### source .venv/bin/activate

#### 5. install require dep
##### pip instll -r requirements.txt

#### 6. create .env from  .env.example

#### 7. setup db
##### python3 -m alembic upgrade head

#### 8. create admin : change details in create_admin.py for admin details and fix
##### python3 -m create_admin

#### 9. start the server
##### uvicorn run app.main:app --reload