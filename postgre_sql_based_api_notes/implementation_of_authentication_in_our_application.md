## Authentication in fastapi

- *Whenever we need to perform authentication, we must first create the user's account, which means user registration, so we need to follow these steps:*

    1. *Create another feature folder named as `Users` for user registration in our web/app, and include the same files you created for other feature folders.*

    2. *So, first we need to open models.py in our registration feature folder, and in it, first `from sqlalchemy import column,{those types name which you want for  your for that coloumns of registration with using commas between them}`*

    3. *Now we need to import the base from the utils folder's db.py file, so we should write `from {source folder}.utils.db import base`.*

    4. *Now we need to create a class named `usermodel` in the same way as the one previously defined in models.py of a feature folder. Use the imported base, assign __tablename__ similarly, and list all column names and their types that we want to store in the table in the same manner.*

    5. *Now we need to open dtos.py and import the Base model from pydantic, like this: `from pydantic import Basemodel` and here we need to create a class named `userSchema` using BaseModel, and in parentheses list all the requirements with their types, which we want to collect from the user for registration.*

    6. *Now we need to open the controllers.py file and import the userSchema there, like this: `from {source folder}.Users.dtos import userSchema`*

    7. *We also need to import `Session`, so write `from sqlalchemy.orm  import Session`, and create a function named `register` with parameters `body: userSchema, db: Session`, Inside the function, we can currently return a message: `return {"msg":"Succesfully registered"}`.*

    8. *Now we need to create a router. Open `router.py` and import the following:*  
        - *`from fastapi import APIRouter, Depends, status`*  
        - *`from sqlalchemy.orm import Session`*  
        - *`from {source folder}.Users.dtos import userSchema`*  
        - *`from {source folder}.utils.db import get_db`*  
        - *`from {source folder}.Users import controller`*

    9. *Create a variable named `user_routes` and assign it `APIRouter(prefix="/user")`. Make a route decorater using the `user_routes` variable for a POST method; in the parentheses, give the endpoint the name `/register_user` and set the response status code to `HTTP_201_CREATED`.*

    10. *Define a function for that decorator route, and in the parentheses write `body:userSchema,db:Session=Depends(get_db)`. The function should return `return controller.register(body,db)`*

    11. *Now open main.py and import the user_routes using `from {source folder}.users.router import user_routes`, and also add `{that variable FastAPI}.include_router(user_routes)`.*

    12. *Now we can test that API and let users use the endpoint `/user/register_user`.*

- *So far we have only created the userSchema, but now we will actually store users in our PostgreSQL database.*

    1. *First, we will add some features to user registration. We need to check whether the username entered by a user already exists in the database. We also need to verify if the email provided by the user already exists for another user; if it does, we will display the user's previous accounts.*

    2. *First, import the user model using `from {source folder}.Users.models import usermodel` and also import HTTPException with `from fastapi import HTTPException` in controller.py.*

    3.  *In the `register` function, before the return line, create a variable named `is_user` and assign it  `db.query(usermodel).filter(usermodel.{column name for taking username in usermodel} == body.{column name for taking username in userSchema}).first()`; and add an if condition using `is_user` that, inside it, raises `HTTPException(400, "Unavailable username")`.*

    4. *In that previous approach, we can also validate the email by using the email address in place of the username.*

    6. *Now, the password received in the body should be converted to a hashed form, which is an encrypted, unreadable string.

    7. *So, firstly, we have to import a library for password hashing using*
    >command:

        pip install 'pwdlib[argon2]'

    8. *Now, in the lines above the `register` function, first import `PasswordHash` from `pwdlib` so that you write `from pwdlib import PasswordHash` and create a variable named `password_hash` assigned to `PasswordHash.recommended()`. Then define a function named `get_hash_password` that takes a parameter `password` and returns `password_hash.hash(password)`.*

    9. *Okay, now we need to add some code to the `register` function before the return statement. First, create a variable named `hash_password` and assign it `get_hash_password(body.password)`. Next, create a variable named `new_user` and assign it `usermodel(password=hash_password, {other fields in usermodel from model.py except password: use their names}=body.{corresponding field name})` for each remaining field in `usermodel`.*

    10. *After this, in the register function, add `db.add(new_user)`On the next line, add `db.commit(new_user)`.On the third line, add `db.refresh(new_user)`,Remove the previous return statement and replace it with `new_user`.*

    11. *Now you can provide your requirement in the API request body, and it will be checked in the pgAdmin database table.*

- *So far we have been creating new accounts, but how will we add the login feature?*

    1. *To create a simple endpoint, first define a class in `dtos.py`.*
        - *The class should be named `loginSchema` and inherit from `BaseModel`.*  
        - *Add the field `username: str` as the first attribute.*  
        - *Add the field `password: str` as the second attribute.*

    2. *Now in controllers.py, import that class beside the previously imported class from dtos.py using a comma.*

    3. *Then, in controllers.py, define a function named `login_user` that takes parameters `body: loginSchema, db: Session` Inside the function, return `Successfully_login`.*

    4. *Now open router.py and import loginSchema, alongside the previously imported userschema, separated by a comma. Create a POST route for login, give endpoint as the `/login` with status_code `HTTP_200_Ok`. The  function of route should accept a body parameter as loginSchema and a db parameter as `Session=Depends(get_db)` in parenthesis.*

    5. *Inside that function, finally return `controller.login_user(body, db)`. Now you can check that API by providing a username and password; if it does not give an internal server error, then your router is working correctly.*

    6. *Now we need to work on this. If the user has entered a username and password, we first need to check whether an account a exists for that username. If it exists, we must verify whether the password is correct or wrong. If both are correct, we will generate a token for that username's account.*

    7. *First, open the `.env` file and, below the `DB_connection`, on the first line write `SECRET_KEY = "09d25e094faa6ca2556c818166b7a9563b93f7099f6f0f4caa6cf63b88e8d3e7"`, on the second line write `ALGORITHM = "HS256"`, and on the third line write `EXP_TIME=30`.*

    8. *Now, in the settings.py file, add the three variables defined in the .env file, along with their types, to the BaseSettings class that uses DB_connection, adding them line by line.*

    9. *And now we need to open controllers.py; in it import these things line by line: first `import jwt`, then `from SRC.utils.settings import final_setting`, and `from datetime import datetime, timedelta`.*

    10. *So now we just need to place another function below the `get_hash_password` function, add another function:*
        ```python
        def verify_password(plain_password, hashed_password):
            return password_hash.verify(plain_password, hashed_password)
        ```
    
    11. *Okay, now inside the `login_user` function, create a variable named `user` and assign it `db.query(usermodel).filter(usermodel.username == body.username).first()`. Then add an if condition that checks whether the entered username is correct:*
    ```python
    if not user:
        raise HTTPException(401,"Invalid user")
    ```
    
    12. *Now for password verification, we need to write code that checks whether the password entered by the user matches the stored hashed password.add an if condition that raises an error when the password is incorrect:*  
    ```python
    if not verify_password(body.password, user.hash_password):
        raise HTTPException(401, f"Incorrect password for {body.username}")
    ```

    13. *Now we need to create a variable named `exp_time` and assign `datetime.now()+timedelta(seconds=final_setting.EXP_TIME)`, and another variable named `token` and assign `jwt.encode({"_id":user.id,"exp":exp_time},final_setting.SECRET_KEY,final_setting.ALGORITHM)`.*

    14. *Finally, you can `return {"token":token}` using this in the request schema body; when you provide the correct username and password, it returns that token. That's how we create a token for an account.*

- *So far we have only been creating the token, but now we will authenticate it.*

    1. *First of all, we need to create a simple router for authentication.* 
        - *To build the router, follow a few important steps:* 
            - *When creating the route, use the `GET` HTTP method and set the endpoint to `/is_auth`.*
            - *The response status code should be `HTTP_200_OK`.*
            - *Additionally, import `APIRouter`, `Depends`, and `status` from FastAPI with `from fastapi import APIRouter,Depends,status`, and import `Request` along with it.* 
            - *In the route function, the parameters should be `request:Request,db:Session=Depends(get_db)`.*

    2. *We need to create a controller.* 
        - *In its controllers, you must create the controller with the following steps:* 
            - *Include `from fastapi HTTPException` and add `Request` separated by a comma.* 
            - *Name the function `authenticate`.* 
            - *For parameters, use `request:Request, db:Session`.* 
            - *Inside it, for now, return only `Done`.*

    3. *Now we validate whether the given token is valid and whether it has expired. For that, we perform the following steps in `controllers.py`.*  
        1. *Import `InvalidTokenError` from the `jwt` module:*  
            ```python  
            from jwt import InvalidTokenError  
            ```  
        2. In Postman, set the request header key to `authorization` and the value to the received token.

        3. In the `authenticate` function, remove the previous return statement and add a try‑except block.*  
            - *Inside the `try` block*:  
                - *Create a variable `key` and assign it the string `"authorization"`.*  
                - *Retrieve the token with `request.headers.get(key)` and store it in a variable `token`.*  
                - *If `token` is missing, raise an HTTP 401 exception:*  
                    ```python 
                    if not token:  
                        raise HTTPException(401, detail=f"No token passed with key: {key}")  
                    ```  
                - *Extract the token string:*  
                    ```python  
                    token = token.split(" ")[-1]  
                    ```  
                - *Decode the token:*  
                    ```python  
                    data = jwt.decode(token, final_setting.SECRET_KEY, final_setting.ALGORITHM)*  
                    ```  
                - *Obtain the user ID:*  
                    ```python  
                    user_id = data.get("_id") 
                    ```  
                - *Query the user from the database:*  
                    ```python  
                    user = db.query(usermodel).filter(usermodel.id == user_id).first()  
                    ```  
                - Return the user object.  
                
            - In the `except` block, catch `InvalidTokenError` and raise an HTTP 401 exception:*  
                ```python  
                except InvalidTokenError:  
                    raise HTTPException(401, detail="Invalid token or token has expired")*  
                ```
    
- *So far we have only been creating routes, but now we will see how to create protected routes. If a user has not logged in or authenticated, they cannot update, delete, or create via any route.*

    1. *First, open the helpers.py in utils folder and import the following items:*
        - `from fastapi import Request,HTTPException,Depends`
        - `from sqlalchemy.orm import Session`
        - `from jwt.exceptions import InvalidTokenError`
        - `import jwt`
        - `from SRC.Users.models import usermodel`
        - `from SRC.utils.settings import final_setting`
        - `from SRC.utils.db import get_db`
    
    2. *Authentication for Feature Routes*
        - *We had created the authentication controller for the users feature in controllers.py; copy it from there and paste it into helpers.py.*
        - *In the routers.py file of any feature that requires authentication, import the following: `from SRC.Users.models import usermodel` and `from SRC.utils.helpers import authenticate`.*
        - *Add the dependency to each route function’s parameters by appending a comma and then `user: usermodel = Depends(authenticate)`.*
        - *After these changes, any delete, update, or create endpoint that includes this line will require a valid authenticated token and will not operate without it.*
