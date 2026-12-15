
import bcrypt


# Generate a password hash
def generate_hash(password):

    password_bytes = password.encode("utf-8")
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password_bytes, salt)

    return hashed.decode("utf-8")


# Check a password against its hash
def is_valid_hash(password, hashed):

    if len(password.encode("utf-8")) > 72:
        return False

    return bcrypt.checkpw(
        password.encode("utf-8"),
        hashed.encode("utf-8")
    )


# Register a new user
def register(conn, username, password):

    username = username.strip()

    if not username or "," in username:
        return False, "Invalid username."

    if len(password) < 8:
        return False, "Password must have at least 8 characters."

    if len(password.encode("utf-8")) > 72:
        return False, "Password is too long."

    hashed = generate_hash(password)

    cursor = conn.execute(
        "INSERT OR IGNORE INTO users (username, password_hash) VALUES (?, ?)",
        (username, hashed)
    )

    conn.commit()

    if cursor.rowcount == 0:
        return False, "Username already exists."

    return True, "Registration successful!"


# Log in an existing user
def login(conn, username, password):

    cursor = conn.execute(
        "SELECT password_hash FROM users WHERE username = ?",
        (username.strip(),)
    )

    user = cursor.fetchone()

    if user is None:
        return False

    return is_valid_hash(password, user[0])
