import mysql.connector
import hashlib
from tkinter import messagebox

DB_HOST = "localhost"
DB_USER = "root"
DB_PASSWORD = ""
DB_NAME = "barangay_new"

SUPER_ADMIN_USERNAME = "admin"
SUPER_ADMIN_PASSWORD = "admin123"

def hash_password(pwd: str) -> str:
    return hashlib.sha256(pwd.encode()).hexdigest()

def get_connection(use_db=True):
    try:
        params = {
            "host": DB_HOST,
            "user": DB_USER,
            "password": DB_PASSWORD,
        }
        if use_db:
            params["database"] = DB_NAME
        conn = mysql.connector.connect(**params)
        return conn
    except mysql.connector.Error as e:
        messagebox.showerror("Database Error", f"Failed to connect to MySQL:\n{e}")
        return None

def init_db():
    conn = get_connection(use_db=False)
    if not conn:
        return False
    cur = conn.cursor()
    try:
        cur.execute(f"CREATE DATABASE IF NOT EXISTS `{DB_NAME}`")
    except mysql.connector.Error as e:
        messagebox.showerror("Database Error", f"Failed to create DB:\n{e}")
        conn.close()
        return False
    conn.commit()
    conn.close()

    conn = get_connection()
    if not conn:
        return False
    cur = conn.cursor()

    # Users
    cur.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INT AUTO_INCREMENT PRIMARY KEY,
        username VARCHAR(100) UNIQUE NOT NULL,
        password_hash VARCHAR(255) NOT NULL,
        full_name VARCHAR(255)
    )
    """)

    # Households
    cur.execute("""
    CREATE TABLE IF NOT EXISTS households (
        id INT AUTO_INCREMENT PRIMARY KEY,
        household_no VARCHAR(50) NOT NULL,
        house_no VARCHAR(50),
        address TEXT,
        head_of_family VARCHAR(255),
        total_members INT
    )
    """)

    # Residents
    cur.execute("""
    CREATE TABLE IF NOT EXISTS residents (
        id INT AUTO_INCREMENT PRIMARY KEY,
        household_id INT,
        full_name VARCHAR(255) NOT NULL,
        age INT,
        gender VARCHAR(20),
        birthday DATE,
        address TEXT,
        contact VARCHAR(50),
        FOREIGN KEY (household_id) REFERENCES households(id) ON DELETE SET NULL
    )
    """)

    # Officials
    cur.execute("""
    CREATE TABLE IF NOT EXISTS officials (
        id INT AUTO_INCREMENT PRIMARY KEY,
        region VARCHAR(255),
        province VARCHAR(255),
        city_municipality VARCHAR(255),
        barangay VARCHAR(255),
        position VARCHAR(255),
        lastname VARCHAR(255),
        firstname VARCHAR(255),
        middlename VARCHAR(255),
        email_address VARCHAR(255),
        barangay_hall_telno VARCHAR(100)
    )
    """)

    conn.commit()

    # Super admin
    cur.execute("SELECT id FROM users WHERE username=%s", (SUPER_ADMIN_USERNAME,))
    if cur.fetchone() is None:
        pwd_hash = hash_password(SUPER_ADMIN_PASSWORD)
        cur.execute("INSERT INTO users (username, password_hash, full_name) VALUES (%s, %s, %s)",
                    (SUPER_ADMIN_USERNAME, pwd_hash, "Super Admin"))
        conn.commit()

    # Insert Officials Data
    cur.execute("SELECT COUNT(*) FROM officials")
    if cur.fetchone()[0] == 0:
        officials_data = [
            ("REGION 11","DAVAO DEL SUR","CITY OF DAVAO","Calinan (Pob.)","Punong Barangay","UNGAB","URSICIO","MANTIZA","","2950191"),
            ("REGION 11","DAVAO DEL SUR","CITY OF DAVAO","Calinan (Pob.)","Sangguniang Barangay Member","ANGCO","PEDRITO","CULASTE","","2950109"),
            ("REGION 11","DAVAO DEL SUR","CITY OF DAVAO","Calinan (Pob.)","Sangguniang Barangay Member","CAMELOTES","LEONARDO","GELBOLINGO","","2950109"),
            ("REGION 11","DAVAO DEL SUR","CITY OF DAVAO","Calinan (Pob.)","Sangguniang Barangay Member","VILLAFUERTE","TRISHA ANN","JASMIN","abbpot2@yahoo.com","2950109"),
            ("REGION 11","DAVAO DEL SUR","CITY OF DAVAO","Calinan (Pob.)","Sangguniang Barangay Member","PEPITO","GEOMAREY","PARDILLO","sheryllpepito@gmail.com","2950109"),
            ("REGION 11","DAVAO DEL SUR","CITY OF DAVAO","Calinan (Pob.)","Sangguniang Barangay Member","FERMENDOZA","NOEL","PPANTORILLA","","2950109"),
            ("REGION 11","DAVAO DEL SUR","CITY OF DAVAO","Calinan (Pob.)","Sangguniang Barangay Member","JUNSAY","JOEL","VIOLATA","","2950109"),
            ("REGION 11","DAVAO DEL SUR","CITY OF DAVAO","Calinan (Pob.)","Sangguniang Barangay Member","QUIAMCO","ANTONIO","JALANG","","2950109"),
            ("REGION 11","DAVAO DEL SUR","CITY OF DAVAO","Calinan (Pob.)","SK Chairperson","MACARAEG","TRIXY MARIE","AGUIO","trexemacaraeg@gmail.com","2950191"),
        ]
        for o in officials_data:
            cur.execute("""
                INSERT INTO officials (region, province, city_municipality, barangay, position, lastname, firstname, middlename, email_address, barangay_hall_telno)
                VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
            """, o)
        conn.commit()

    conn.close()
    return True

# ------------------- User Functions -------------------
def verify_user(username, password_hash):
    conn = get_connection()
    if not conn:
        return False
    cur = conn.cursor()
    cur.execute("SELECT id FROM users WHERE username=%s AND password_hash=%s", (username, password_hash))
    result = cur.fetchone()
    conn.close()
    return result is not None

# ------------------- Residents -------------------
def get_all_residents():
    conn = get_connection()
    if not conn:
        return []
    cur = conn.cursor()
    cur.execute("""
        SELECT r.id, h.household_no, r.full_name, r.age, r.gender, r.birthday, r.address, r.contact, r.household_id
        FROM residents r
        LEFT JOIN households h ON r.household_id=h.id
        ORDER BY r.full_name
    """)
    data = cur.fetchall()
    conn.close()
    return data

def add_resident(full_name, age, gender, birthday, address, contact, household_id):
    conn = get_connection()
    if not conn: return
    cur = conn.cursor()
    cur.execute("INSERT INTO residents (household_id, full_name, age, gender, birthday, address, contact) VALUES (%s,%s,%s,%s,%s,%s,%s)",
                (household_id, full_name, age, gender, birthday if birthday else None, address, contact))
    conn.commit()
    conn.close()

def update_resident(resident_id, full_name, age, gender, birthday, address, contact, household_id):
    conn = get_connection()
    if not conn: return
    cur = conn.cursor()
    cur.execute("""
        UPDATE residents SET household_id=%s, full_name=%s, age=%s, gender=%s, birthday=%s, address=%s, contact=%s WHERE id=%s
    """, (household_id, full_name, age, gender, birthday if birthday else None, address, contact, resident_id))
    conn.commit()
    conn.close()

def delete_resident(resident_id):
    conn = get_connection()
    if not conn: return
    cur = conn.cursor()
    cur.execute("DELETE FROM residents WHERE id=%s", (resident_id,))
    conn.commit()
    conn.close()

# ------------------- Households -------------------
def get_all_households():
    conn = get_connection()
    if not conn: return []
    cur = conn.cursor()
    cur.execute("SELECT id, household_no, house_no, address, head_of_family, total_members FROM households ORDER BY household_no")
    data = cur.fetchall()
    conn.close()
    return data

def add_household(household_no, house_no, address, head_of_family, total_members):
    conn = get_connection()
    if not conn: return
    cur = conn.cursor()
    cur.execute("INSERT INTO households (household_no, house_no, address, head_of_family, total_members) VALUES (%s,%s,%s,%s,%s)",
                (household_no, house_no, address, head_of_family, total_members))
    conn.commit()
    conn.close()

def update_household(household_id, household_no, house_no, address, head_of_family, total_members):
    conn = get_connection()
    if not conn: return
    cur = conn.cursor()
    cur.execute("UPDATE households SET household_no=%s, house_no=%s, address=%s, head_of_family=%s, total_members=%s WHERE id=%s",
                (household_no, house_no, address, head_of_family, total_members, household_id))
    conn.commit()
    conn.close()

def delete_household(household_id):
    conn = get_connection()
    if not conn: return
    cur = conn.cursor()
    cur.execute("DELETE FROM households WHERE id=%s", (household_id,))
    conn.commit()
    conn.close()

# ------------------- Officials -------------------
def get_all_officials(keyword=""):
    conn = get_connection()
    if not conn: return []
    cur = conn.cursor()
    if keyword:
        q = """
        SELECT id, region, province, city_municipality, barangay, position,
               lastname, firstname, middlename, email_address, barangay_hall_telno
        FROM officials
        WHERE region LIKE %s OR province LIKE %s OR city_municipality LIKE %s OR barangay LIKE %s
              OR position LIKE %s OR lastname LIKE %s OR firstname LIKE %s
        ORDER BY position, lastname
        """
        p = tuple(["%"+keyword+"%"]*7)
        cur.execute(q,p)
    else:
        cur.execute("SELECT id, region, province, city_municipality, barangay, position, lastname, firstname, middlename, email_address, barangay_hall_telno FROM officials ORDER BY position, lastname")
    data = cur.fetchall()
    conn.close()
    return data