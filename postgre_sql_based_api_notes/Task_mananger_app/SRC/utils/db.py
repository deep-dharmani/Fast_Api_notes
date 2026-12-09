from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,declarative_base
from postgre_sql_based_api_notes.Task_mananger_app.SRC.utils.settings import final_setting
base=declarative_base()
enginue=create_engine(url=final_setting.DB_connection)
sesion=sessionmaker(bind=enginue)
def get_db():
    session=sesion()
    try:
        yield session
    finally:
        session.close()