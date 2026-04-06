# Vehicle-Doc-V-System
This is a Django-based web application for verifying vehicle documents efficiently and securely. This system allows users to upload, validate, and manage
vehicle-related documents through a simple and responsive interface.

---

#### Features #####
- Vehicle document verification
- Upload and manage documents
- Secure backend handling
- Responsive UI using Bootstrap

---

#### Tech Stack ####
- **Backend:** Django (Python)
- **Database:** SQLite
- **Frontend:** HTML, CSS, Bootstrap (with Django templates)
- **Environment Management:** virtual environment (venv)

---

#### Setup Instructions ####

### 1. Clone the Repository
```
git clone https://github.com/your-username/vehicle-verification.git
cd vehicle-verification
```
### 2. Create Virtual Environment
```
python -m venv venv_name
```
### 3. Activate Virtual Environment
```
```
Windows
```
venv_name\Scripts\activate
```
Mac/Linux
```
source venv_name/bin/activate
```
### 4. Install Dependencies
```
pip install -r requirements.txt
```
### 5. Setup Environment Variables and add
```
SECRET_KEY=your_secret_key
DEBUG=True
ALLOWED_HOSTS= your_local_host
```
### 6. Apply Migrations
```
python manage.py migrate
```
### 7. Run Development Server
```
python manage.py runserver
```
