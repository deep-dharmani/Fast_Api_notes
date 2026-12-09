- *So far we have only been creating tables, but we cannot identify which user created each table and who has access to it,In our project, many users have logged in, and when they store data in a table or any feature, it is not clear which item belongs to which user.Therefore, we need to implement a way to record which user created each record,This may solve the problem.*.

## One-to-many Database  relationship:

- *If we add a `users_id` column to our data table, then when a user inserts a row, their ID will be automatically recorded, allowing us to retrieve all data for any particular user.Thus, in a users table, a column can be used to access many rows in other data table,This is a one-to-many relationship, meaning one column corresponds to many rows. For this, we need to follow these steps:*

    - *So, first we need to open models.py in the data‑based feature folder. In the import line where many items are imported from SQLAlchemy, add `ForeignKey` after a comma. In the `Table_model` class, which inherits from `Base`, add a column as follows: `user_id = Column(Integer, ForeignKey("User_table.id", ondelete="CASCADE"))`.*

    - *Then we have to install Alembic, but first ensure your terminal's virtual environment is activated. All SQLAlchemy packages should be installed in that environment before running the command:*  
    ```bash
    pip install alembic
    ```

    - *Then we need to install their migration setup for that run command:*
    ```
    alembic init migration
    ```

    - *It automatically creates a folder named `migration`.Inside it, a file named `env.py` exists,In that file, import the following: `from {sourcefolder}.user.models import usermodel`, `from {sourcefolder}.{feature folder}.models import Table_model`, `from SRC.utils.settings import final_setting`, and `from SRC.utils.db import base`.*

    - *Also, inside that, you need to find the code line `target_metadata = None` and replace it with `target_metadata = base.metadata`.*

    - *Run the following commands in the terminal:*  
 
```bash 
alembic revision --autogenerate -m "Add user_id to user_tasks" 
```
```bash
    alembic upgrade head  
```
- 
    - *Now it automatically adds another column in user_table.*

    - *But it still does not take the user ID. To fix this, open `router.py` in the feature folder. In the `/create` route, change the return line from `controllers.create_item(body, db)` to `controllers.create_item(body, db, user)`.* 

    - *Next, open `controllers.py` in the same data‑based feature folder and import the user model: `from {source folder}.user. models import usermodel`.*  

    - *In the `create_item` controller, add a new parameter `user: usermodel` (preceded by a comma).* 

    - *Within that controller, modify the `new_table` variable to include `user_id=user.id` in the column set.*

    - *Then open `dtos.py` of the feature folder. In the class that inherits from Pydantic's `BaseModel`, add the field `user_id:int|None = 0`.*  

    - *Now, when you pass a token in the header and provide the request body, the data will be stored with the user's ID. If no token is provided, the `user_id` will be null.*

    - *However, there is another problem: if any user passes a token, they receive all data rows.We need to implement a solution so that users can only view their own data.We will verify the user ID from the token and return only the data stored with that token, i.e., rows where the user_id column matches the user's ID.*

    - *Open router.py and locate the route that has the endpoint `/all_rows`. In the function, add another parameter using a comma: `user: usermodel = Depends(authenticate)`.*

    - *Then open controllers.py. There is a controller for that route; in the parameters of that controller, add `user: usermodel`.* 

    - *Inside that controller there is a variable that stores `db.quarry(Table_model).all()`. Convert that to `db.quarry(Table_model).filter(Table_model.user_id==user.id)`.*

    - *Now you can make your own modifications inside your routes as you like.*