## update table 

1. *First open `routers.py` make a put param using the variable of APIRouter and give endpoint as `update_table/{{speciallity row name}}`.*

2. *Define a function with name `update_table` in the parenthesis of that write `body:{That imported class from dtos},{speciallity for all rows}:{type of that speciallity},db=Depends({imported function from db.py})`*

3. *Open controller.py and define a function with name as `update_table` in the parenthesis of that write `body:{imported class from model.py},{speciallity for all rows}:{type of that speciallity},db:Session`*

4. *Inside that, make a variable with name `one_row` in that variable write`db.query({Imported class from model.py}).filter({Imported class from model.py}.{Specialty for all rows}:{type of that specialty}).first()`*

5. *Make an if condition and write command as `not one_row`and inside that identified condition, write `raise HTTPException(404, detail="not found")`.*

6. *Outside of that idented block condition of if, write `one_row.{row name}=body.{row name}` and write in that form for all rows, line by line.*

7. *Write `db.add(one_row)` on the next line and on another line, write `db.commit()` also write on another line: `db.refresh(one_row)`.*

8. *And finally, return a dictionary with key `message` and value `f"updated successfully {one_row}"`.*

9. *Now open routers.py and, in the previous function, return `controllers.update_table(body,{speciallity row_name},db)`*

10. *Now you can use that by using the endpoint as `/update_table/{speciallity row value}`*.



## Delete task

1. *First, in controllers.py, define a function named as`delete_table`.*

2. *Write it`{speciallity for all rows}:{type of that speciallity},db:Session` inside the parentheses of that function.*

3. *Inside a function, create a function named `one_row` and write the following statement: `db.query({Imported class from model.py}).filter({Imported class from model.py}.{Specialty for all rows}:{type of that specialty}).first()`*

4. *Create an if statement with the condition `not one_row`, and within that block raise `HTTPException(404, detail="not found")`.*

5. *Write `db.delete(one_row)` on the next line, then `db.commit()` on another line, and `db.refresh(one_row)` on a third line.*

6.  *And finally, return a dictionary with key `message` and value `f"deletd successfully"`.*

7. *Now, to create routes for this function, we should first open router.py.*

8. *Make a delete parameter using the APIRouter variable and set the endpoint as `delete_table/{{speciallity row name}}`.*

9. *Define a function with name `delete_table` in the parenthesis of that write `{speciallity for all rows}:{type of that speciallity},db=Depends({imported function from dvb.py})`.*

10. *Now return `controllers.delete_table(body,{speciallity row_name},db)`*

11. *Now you can use that by using the endpoint as `/Delete_table/{speciallity row value}`.*
