from jose import jwt

SECRET_KEY = "secret123"

data = {
    "user_id": 1
}

token = jwt.encode(
    data,
    SECRET_KEY,
    algorithm="HS256"
)

print(token)






decoded = jwt.decode(
    token,
    SECRET_KEY,
    algorithms=["HS256"]
)

print(decoded)