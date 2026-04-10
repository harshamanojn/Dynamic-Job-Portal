Installation Steps

Step 1: Change Directory Path

cd job_portal

Step 2: Create and Activate a Virtual Environment

python -m venv venv

Activate the virtual environment:

Windows:

venv\Scripts\activate

Mac/Linux:

source venv/bin/activate

Step 3: Install Dependencies

pip install -r requirements.txt

Step 4: Configure Database

By default, SQLite is used. To use PostgreSQL, update settings.py:

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'your_db_name',
        'USER': 'your_db_user',
        'PASSWORD': 'your_db_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}

Step 5: Apply Migrations

python manage.py makemigrations
python manage.py migrate

Step 6: Create a Superuser (For Admin Access)

python manage.py createsuperuser

Follow the prompts to enter username, email, and password.

Step 7: Run the Development Server

python manage.py runserver

Visit http://127.0.0.1:8000/ in your browser.


Admin Access

Visit http://127.0.0.1:8000/admin/ and log in with the superuser credentials.