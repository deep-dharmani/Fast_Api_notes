1. ## Installation of postgresql database

    1. *First, install the application locally. Visit https://www.enterprisedb.com/downloads/postgres-postgresql-downloads and download the version appropriate for your system. Then refer to the Windows installation guide at https://www.enterprisedb.com/docs/supported-open-source/postgresql/installing/windows/.*

    2. *Then in terminal first set up the FastAPI system for that project folder and run the following command:*
    > *command:*

            pip install SQLAlchemy

    3. *After that, the library **pydantic‑settings** helps us load environment variables in a FastAPI application because we configure environment variables for that.*
    > *command:*

            pip install pydantic_settings

2. ## Connection with PostgreSQL

    1. *Open the pgAdmin window. In the left bar, open Object Explorer, select the server, then select the directory, and open its Properties. At the top, click the Connection tab to view the details.*

    2. *Read all the details and, in the `.env` file of your project folder, create a variable named `db_connection` containing the following string:*
    > *link:*
        `postgresql://{username}:{password}@{hostname}:{port}/{maintained_database}`
    Replace the placeholders in curly braces with your own values and remove the braces.


    3. *Open `settings.py` in the `utils` folder of your source directory. Use it to load `db_connection` with FastAPI as follows:*

        1. *Write **`from pydantic_settings import BaseSettings, SettingsConfigDict`**.*

        2. *Write **`from pathlib import Path`** and on the next line write **`BASE_DIR = Path(__file__).resolve().parents[2]`**.*

        3. *Create a class named `Settings` that inherits from **`BaseSettings`**.*

        4. *Inside that class, create a variable `model_config` and assign **`SettingsConfigDict(env_file=BASE_DIR / ".env", extra="ignore")`** to it.*

        5. *Also declare **`db_connection: str`** in the class, and outside the class write **`final_setting = Settings()`**.*
    4. *Now configure the database using SQLAlchemy. Open `db.py` and perform the following steps:*

        1. *Write **`from sqlalchemy import create_engine`** and on the next line write **`from sqlalchemy.orm import sessionmaker, declarative_base`**.*

        2. *Write **`from {source_file_name}.utils.settings import final_setting`**.*

        3. *Create a variable `base` and assign **`declarative_base()`** to it. Then create a variable `engine` and assign **`create_engine(url=final_setting.db_connection)`** to it.*

        4. *Create a variable `local_session` and assign **`sessionmaker(bind=engine)`** to it.*

        5. *Define a function `get_db` that provides a session when needed.*

        6. *Inside that function, create a variable `session` and assign **`local_session()`** to it.*

        7. *Using `try`/`finally` indentation, write **`yield session`** in the `try` block and **`session.close()`** in the `finally` block.*

    5. *Connect `base` and `engine` with `main.py` as follows:*

        1. *First write **`from fastapi import FastAPI, Depends`** and create a variable **`FastAPI()`** with the argument `title=` set to your desired FastAPI application name.*

        2. *At the top, write **`from {source_folder}.utils.db import base, engine`**.*

        3. *Then write **`base.metadata.create_all(engine)`**.*

    6. *Now work in the features folder. Open `model.py` of the feature folder:*

        1. *Write **`from sqlalchemy import Column, String, Integer, Boolean`**.*

        2. *On the next line write **`from {source_file}.utils.db import base`** because `base` connects the model (or main table) to the actual database.*

        3. *Create a class named after your feature that inherits from `base`.*

        4. *Inside the class, define the dunder variable `__tablename__` with the name you want for the table (enclosed in double quotes).*

        5. *Define the columns for the table using the form `{column_name} = Column(Integer/String/Boolean)`.*

    7. *Create separate routes by opening `router.py` and performing the following steps:*

        1. *Import the API router from FastAPI: **`from fastapi import APIRouter`**.*

        2. *Create a variable `routes` and assign **`APIRouter(prefix="/{your_feature_name}")`** to it.*

        3. *Open `main.py` and connect the router to the main application. First write **`from src.{feature_file_name}.router import {router_variable}`**, then write **`{fastapi_variable}.include_router({router_variable})`**.*

    8. *Open `dtos.py` to define the request body schema using Pydantic:*

        1. *Write **`from pydantic import BaseModel`**.*

        2. *Create a class that inherits from `BaseModel`.*

        3. *Inside that class, list all required fields with their data types, optionally setting default values. This class defines the request body schema.*

    9. *Connect the schema with the router so that the request body is received correctly:*

        1. *In the router file, import the request‑body class from `dtos.py`,also import `get_db` from `db.py` and `from sqlalchemy.orm import Session`*

        2. *Create a POST endpoint using the `APIRouter` variable. In the function signature, write **`body: {ImportedDTOClass}, db:Session = Depends(get_db)`**.*

    10. *Open `controller.py`. Import the schema class from `dtos.py`, the model class from `model.py`, and **`from sqlalchemy.orm import Session`**. Define a function with the signature **`def create_item(body: {ImportedDTOClass}, db: Session):`**. Inside the function:*

        1. *Create a variable `data = body.model_dump()`.*

        2. *Create a variable `new_table = {ModelClass}({column_name}=data["{field_name}"], ...)`, including all columns you want to set.*

        3. *Add the new record: `db.add(new_table)`.*

        4. *Commit the transaction: `db.commit()`.*

        5. *Refresh the instance: `db.refresh(new_table)`.*
    11. *Finally, run the application with Uvicorn from `main.py` and send your requests.*

    12. *In pgAdmin, click on the server, then the database, and select the maintenance database you specified in the URL. Open **Schemas**, locate the table you created, right‑click to view/edit, and select **View/Edit Data → All Rows**. You will see the columns you inserted, confirming that the API stored the information correctly.*
