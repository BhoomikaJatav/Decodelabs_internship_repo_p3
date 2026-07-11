# from fastapi import FastAPI, status
# from pydantic import BaseModel

# # 1. Start the FastAPI Engine
# app = FastAPI()

# # 2. Define what a "User" should look like (Data Validation contract)
# class User(BaseModel):
#     id: int
#     name: str

# # 3. Create a GET Route (Retrieves data, Safe action, No request body)
# @app.get("/users")
# def get_users():
#     # Returning a structured JSON response
#     return [
#         {"id": 1, "name": "Alice"},
#         {"id": 2, "name": "Bob"}
#     ]

# # 4. Create a POST Route (Creates a resource, returns 201 Created status code)
# @app.post("/users", status_code=status.HTTP_201_CREATED)
# def create_user(user: User):
#     # This processes the payload completely stateless
#     return {
#         "status": "success",
#         "message": "User created in memory!",
#         "data": user
#     }



# from fastapi import FastAPI, HTTPException
# from pydantic import BaseModel
# from prisma import Prisma

# app = FastAPI(title="TripNest Backend")
# db = Prisma()

# # 1. Turn on the Database Connection when the server starts
# @app.on_event("startup")
# async def startup():
#     await db.connect()

# # 2. Safely close the connection when the server stops
# @app.on_event("shutdown")
# async def shutdown():
#     await db.disconnect()

# # 3. The Contract for incoming JSON data
# class UserCreate(BaseModel):
#     email: str
#     age: int

# # 4. Our First Database Route: CREATE (POST)
# @app.post("/users", status_code=201)
# async def create_user(user_data: UserCreate):
#     try:
#         # Save the user permanently to PostgreSQL
#         new_user = await db.user.create(
#             data={
#                 "email": user_data.email,
#                 "age": user_data.age,
#             }
#         )
        
#         return {
#             "message": "User saved successfully!",
#             "user": {
#                 "id": str(new_user.id), # BigInt must be converted to a string for JSON
#                 "email": new_user.email,
#                 "age": new_user.age
#             }
#         }
#     except Exception as e:
#         # The Immune System: If PostgreSQL rejects a duplicate email
#         raise HTTPException(status_code=409, detail="User with this email already exists.")
#     # 5. Our Second Database Route: READ (GET)
# @app.get("/users", status_code=200)
# async def get_users():
#     # Fetch all users permanently stored in the PostgreSQL vault
#     all_users = await db.user.find_many()
    
#     # Format the data (and safely convert the BigInt ID to a string)
#     formatted_users = []
#     for user in all_users:
#         formatted_users.append({
#             "id": str(user.id),
#             "email": user.email,
#             "age": user.age,
#             "is_active": user.is_active,
#             "created_at": user.created_at
#         })
        
#     return {"status": "success", "data": formatted_users}


# # 6. Our Third Database Route: DELETE
# @app.delete("/users/{user_email}", status_code=204)
# async def delete_user(user_email: str):
#     try:
#         # Delete a specific user based on their unique email
#         await db.user.delete(
#             where={
#                 "email": user_email
#             }
#         )
#         return # A 204 No Content status code returns absolutely no JSON body
#     except Exception:
#         raise HTTPException(status_code=404, detail="User not found.")
    


#     from fastapi import FastAPI, HTTPException
# from pydantic import BaseModel
# from prisma import Prisma
# from passlib.context import CryptContext # 1. Import our security library

# app = FastAPI(title="TripNest Backend")
# db = Prisma()

# # 2. Configure the Argon2id hashing engine
# pwd_context = CryptContext(schemes=["argon2"], deprecated="auto")

# # Helper function to grind the password into a hash
# def get_password_hash(password: str) -> str:
#     return pwd_context.hash(password)

# @app.on_event("startup")
# async def startup():
#     await db.connect()

# @app.on_event("shutdown")
# async def shutdown():
#     await db.disconnect()

# # 3. Update the Contract to require a password from the frontend
# class UserCreate(BaseModel):
#     email: str
#     password: str # NEW FIELD
#     age: int

# # 4. The Secure Front Door Route
# @app.post("/users", status_code=201)
# async def create_user(user_data: UserCreate):
#     try:
#         # A. Intercept and hash the plain-text password
#         hashed_password = get_password_hash(user_data.password)

#         # B. Save the hashed string to the vault (NEVER the plain text)
#         new_user = await db.user.create(
#             data={
#                 "email": user_data.email,
#                 "password": hashed_password,
#                 "age": user_data.age,
#             }
#         )
        
#         # C. Return the profile (Notice we DO NOT send the password back!)
#         return {
#             "message": "User saved securely!",
#             "user": {
#                 "id": str(new_user.id),
#                 "email": new_user.email,
#                 "age": new_user.age
#             }
#         }
#     except Exception as e:
#         raise HTTPException(status_code=409, detail="User with this email already exists.")






# project : 3
from datetime import datetime, timedelta
import os
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from jose import jwt
from passlib.context import CryptContext
from pydantic import BaseModel
from prisma import Prisma

# 0. Load hidden environment variables from .env
load_dotenv()

app = FastAPI(title="TripNest Backend")
db = Prisma()

# 1. Configure the Argon2id hashing engine
pwd_context = CryptContext(schemes=["argon2"], deprecated="auto")

# 2. JWT Configuration & Secrets Management
SECRET_KEY = os.getenv(
    "JWT_SECRET", "super_secret_tripnest_key_change_this_in_production"
)
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60


# --- Cryptographic Helpers ---
def get_password_hash(password: str) -> str:
  """Grinds plain-text passwords into an irreversible Argon2id hash."""
  return pwd_context.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
  """Verifies a plain-text guess against the stored database hash."""
  return pwd_context.verify(plain_password, hashed_password)


def create_access_token(data: dict) -> str:
  """Creates a signed JWT wristband with an expiration timestamp."""
  to_encode = data.copy()
  expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
  to_encode.update({"exp": expire})
  return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)


@app.on_event("startup")
async def startup():
  await db.connect()


@app.on_event("shutdown")
async def shutdown():
  await db.disconnect()


# --- Data Contracts ---
class UserCreate(BaseModel):
  email: str
  password: str
  age: int


class UserLogin(BaseModel):
  email: str
  password: str


# --- API Endpoints ---


# 1. THE FRONT DOOR: Secure Registration
@app.post("/users", status_code=201)
async def create_user(user_data: UserCreate):
  try:
    hashed_password = get_password_hash(user_data.password)
    new_user = await db.user.create(
        data={
            "email": user_data.email,
            "password": hashed_password,
            "age": user_data.age,
        }
    )
    return {
        "message": "User saved securely!",
        "user": {
            "id": str(new_user.id),
            "email": new_user.email,
            "age": new_user.age,
        },
    }
  except Exception:
    raise HTTPException(
        status_code=409, detail="User with this email already exists."
    )


# 2. THE VIP WRISTBAND: Secure Login
@app.post("/login", status_code=200)
async def login_user(credentials: UserLogin):
  # A. Look up user in the PostgreSQL vault
  user = await db.user.find_unique(where={"email": credentials.email})
  if not user:
    # Default to deny with 401 Unauthorized if account does not exist
    raise HTTPException(status_code=401, detail="Invalid email or password.")

  # B. Verify password using Argon2id mechanical grinder
  if not verify_password(credentials.password, user.password):
    # Default to deny with 401 Unauthorized if password does not match
    raise HTTPException(status_code=401, detail="Invalid email or password.")

  # C. Generate the JWT token signed with our hidden Master Key
  access_token = create_access_token(
      data={"sub": user.email, "user_id": str(user.id)}
  )

  return {
      "access_token": access_token,
      "token_type": "bearer",
      "message": "Login successful! VIP Wristband issued.",
  }