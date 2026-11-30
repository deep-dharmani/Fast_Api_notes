*When we are working on a professional application or web app, we should not implement it at a beginner level; it should be production-ready. For that, we should make some changes like these following:* 

- *First of all, we need to add some things to our route parameters.*

    1. *First, import the status code in `routers.py` from fastaPI, placing it after `Depends` and separating with a comma, using the name `status`.*

    2.  *We now need to write the status code in the parentheses of each route's parameters after the endpoint, something like: `status_code=status.{status_name}` and we should provide separate codes for each method: for `post` and `put` use `HTTP_201_CREATED`, for `get` use `HTTP_200_OK`, and for `delete` use `HTTP_204_NO_CONTENT`.*

    3. *Now we need to make additional changes for the `Delete` parameter. In the controller function for that delete operation, which is defined in `controllers.py`, remove the return statement at the end and replace it with `None` as the return value.*

- *If we want to include only specific values in the response body, we can define them using DTO schemas.*

    1. *So first of all we need to open dtos.py; in it we have to create another class similar to the previous schema class using that Pydantic BaseModel, whose name we can keep as `Responseschema`.*

    2. *Now, in this class, similar to how we listed the previous values and their types in the previous class, we need to define all the values we want to include in the response body.*

    3. *Now, in `routers.py`, after the previously imported schema‑body class from `dtos.py`, add a comma and import the class that is now used for the response body and in the parentheses of that route's parameter, we need to add one more item separated by a comma: `response_model={that imported class}`,
    
    4. *For that route, the function defined in `controller.py` should return only the variable that checks the data query, removing any other previous content.* Therefore, it is important that when working on login functionality, we do not include the user's password or similar sensitive data directly in any API response body. For security reasons, we should avoid exposing such information; therefore, we can use this approach.*
