>*pydantic:*  
1. *Imagine if, in a request body, someone uses a string where an integer is expected, the request contains an incorrect data type, which would normally cause an error.* 

2. *Python provides a built‑in library called pydantic.*  

3. *In pydantic we define the exact shape we expect, specifying each field, its type, and validation rules.* 

4. *Pydantic examines the incoming request; if it does not follow our rules, it rejects the request and returns a clear explanation of what is wrong.*  

5. *Because the request body is JSON, pydantic converts it into a proper Python object with validated fields, which the function then receives, processes, and returns a result.*  
*For example, see the programs:*  
*https://github.com/deep-dharmani/Fast_Api_notes/blob/main/practice_projects/age_to_apply.py*  
                                    *and*  
*https://github.com/deep-dharmani/Fast_Api_notes/blob/main/practice_projects/health_insurance.py*